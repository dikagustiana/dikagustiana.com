"""Masukan REKAAN PRD-25 (pabrik produk perawatan diri dan rumah tangga rekaan: produk cair (sampo dan sabun cair),
deterjen bubuk, sabun batangan, maklon private label), tiga bulan BP Jan-Mar 2027. Satuan produk: pcs.

Pakai: python3 tulis_masukan.py [folder keluaran]   (baku: /home/claude/backtest/PRD-25/masukan)
Lapis umum berangkat dari masukan PRD-03/PRD-24 (struktur sama, besaran disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditaruh di lapis paling khusus: sel engine yang punya pengisi lapis 3 (masuk_ke) tidak diisi langsung.
Semua angka REKAAN. Tanpa nama perusahaan, orang, merek, atau kota.
"""
import csv, os, sys
from fractions import Fraction as F

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/PRD-25/masukan'
os.makedirs(OUT, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HARI = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
K3, E = 'L3.PRD25.', 'L2.E2.'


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
P = ['produk cair (sampo dan sabun cair)', 'deterjen bubuk', 'sabun batangan', 'maklon private label']
CR, BB, SB, MK = P
C = ['ritel modern', 'distributor dan grosir', 'pemilik merek maklon', 'daring']
RTL, DST, MKL, DRG = C
S = ['penimbangan dan mixing bulk', 'filling dan capping', 'plodding dan stamping', 'labeling dan packing', 'uji dan rilis']
MIX, FIL, PLD, PCK, UJI = S
BASIS_UPAH = {MIX: 'BULANAN', FIL: 'JAM', PLD: 'BULANAN', PCK: 'BORONG', UJI: 'BULANAN'}
M = ['bahan baku bulk', 'noodle sabun', 'pewangi dan aktif', 'kemasan primer', 'label', 'karton']
BLK, NDL, PWG, KMS, LBL, KRT = M
BASIS_PAKAI = {BLK: 'MASUK', NDL: 'MASUK', PWG: 'MASUK', KMS: 'BAGUS', LBL: 'BAGUS', KRT: 'BAGUS'}
J = ['listrik', 'uap']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
     'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
KLP = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
DEPT = 'keuangan dan umum'
# aset: tujuan, umur bulan, tgl perolehan, harga awal, akum awal, nilai sisa
AS = {
 'tangki mixing dan lini filling': ('PABRIK', 120, '2021-01', 4800000000, 2880000000, 0),
 'lini plodding dan stamping': ('PABRIK', 96, '2023-01', 1920000000, 960000000, 0),
 'mesin filling tambahan': ('PABRIK', 96, None, 0, 0, 40000000),
 'kendaraan distribusi': ('JUAL', 96, '2023-01', 400000000, 160000000, 80000000),
 'peralatan kantor': ('UMUM', 36, '2025-07', 60000000, 30000000, 0),
}
SEWA = 'gudang bahan kemasan'

ang = [['p', 'E2', p, ''] for p in P] + [['c', 'E2', c, ''] for c in C]
ang += [['s', 'E2', s, f'{K3}BASIS_UPAH_L3={BASIS_UPAH[s]}'] for s in S]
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
for t, v in zip(T, (5, 4, 7)): add('L1.1.HARI_LIBUR', '', t, v)      # Maret: libur hari raya dan cuti bersama
for t in T: add('L1.1.INFLASI', '', t, 0.003)
add('L1.1.NAIK_UPAH', '', '2027-01', 0.065)

# ---------------------------------------------------------------- penjualan
# Volume jual tidak punya pengisi lapis 3 di paket ini (VOL_PCS hanya membaca): diisi langsung di engine.
# Februari stok dibangun menjelang hari raya; Maret permintaan ritel tinggi, hari kerja sedikit.
VOL = {  # p -> volume total per bulan; porsi kanal
 CR: ((62000, 76000, 80000), {RTL: .45, DST: .40, DRG: .15}),
 BB: ((48000, 58000, 60000), {RTL: .40, DST: .55, DRG: .05}),
 SB: ((200000, 240000, 250000), {RTL: .35, DST: .60, DRG: .05}),
 MK: ((20000, 22000, 26000), {MKL: 1}),
}
for p, (tot, porsi) in VOL.items():
    for c, q in porsi.items(): bulanan(E + 'VOL_JUAL', ix(p=p, c=c), [round(v * q) for v in tot])
HRG = {CR: {RTL: 23000, DST: 21000, DRG: 24000}, BB: {RTL: 16000, DST: 14500, DRG: 16500},
       SB: {RTL: 4900, DST: 4500, DRG: 5100}, MK: {MKL: 20000}}
for p, hc in HRG.items():
    for c, v in hc.items(): add(K3 + 'HARGA_DAFTAR', ix(p=p, c=c), '*', v)
add(K3 + 'HARGA_DAFTAR', ix(p=MK, c=MKL), '2027-03', 20500)      # harga maklon naik di Maret (bahan naik diteruskan)
for c, v in {RTL: .10, DST: .05, DRG: .08}.items(): add(K3 + 'DISKON_KANAL', ix(c=c), '*', v)
RET = {(CR, RTL): .01, (CR, DST): .005, (CR, DRG): .02, (BB, RTL): .01, (BB, DST): .004, (SB, RTL): .008, (SB, DST): .003, (SB, DRG): .01,
       (MK, MKL): .003}
for (p, c), v in RET.items(): add(K3 + 'RETUR_KANAL', ix(p=p, c=c), '*', v)
add(E + 'KLAIM_PCT', ix(p=CR, c=RTL), '*', .003)               # engine tanpa pengisi lapis 3: klaim kemasan bocor di ritel modern
for p, v in {BB: .3, SB: .5}.items(): add(K3 + 'AFAL_JUAL_PCT', ix(p=p), '*', v)   # cair dan maklon: reject dibuang (bulk tidak bisa dijual)
for p, v in {BB: 3000, SB: 800}.items(): add(K3 + 'NRV_AFAL', ix(p=p), '*', v)

# ---------------------------------------------------------------- kapasitas dan jam (lapis 3)
LINI = {MIX: 2, FIL: 1, PLD: 1, PCK: 2, UJI: 1}
SHIFT = {MIX: 2, FIL: 2, PLD: 2, PCK: 1, UJI: 1}
JAMSH = {MIX: 7, FIL: 7, PLD: 7, PCK: 8, UJI: 8}
KAPJ = {MIX: 1500, FIL: 600, PLD: 1100, PCK: 2000, UJI: 6000}
SETUP_JAM = {MIX: 1, FIL: 1.5, PLD: 2, PCK: .5}
SETUP_KALI = {MIX: 30, FIL: 24, PLD: 8, PCK: 20}
HENTI_LAIN = {MIX: .05, FIL: .06, PLD: .07, PCK: .03, UJI: .02}
ORANG = {MIX: 3, FIL: 6, PLD: 4, PCK: 10, UJI: 3}
for s in S:
    add(K3 + 'BASIS_UPAH_L3', ix(s=s), '*', BASIS_UPAH[s])
    add(K3 + 'LINI_L3', ix(s=s), '*', LINI[s]); add(K3 + 'SHIFT_L3', ix(s=s), '*', SHIFT[s]); add(K3 + 'JAM_SHIFT_L3', ix(s=s), '*', JAMSH[s])
    add(K3 + 'KAP_JAM_L3', ix(s=s), '*', KAPJ[s]); add(K3 + 'HENTI_LAIN_PCT', ix(s=s), '*', HENTI_LAIN[s]); add(K3 + 'ORANG_LINI', ix(s=s), '*', ORANG[s])
    if s in SETUP_JAM: add(K3 + 'SETUP_JAM', ix(s=s), '*', SETUP_JAM[s]); add(K3 + 'SETUP_KALI', ix(s=s), '*', SETUP_KALI[s])
add(E + 'SHIFT_CADANGAN', ix(s=FIL), '*', 1)                     # engine tanpa pengisi lapis 3
add(E + 'BIAYA_SHIFT_DASAR', ix(s=FIL), '*', 60000000)
add(E + 'HC_HARIAN', '', '*', 10)
add(K3 + 'UTIL_NORMAL', '', '*', 0.85)
# rute: cair, bubuk, maklon: mixing -> filling -> packing -> uji; sabun batangan: plodding -> packing -> uji.
# Sejak rute produk (BP-SKEMA §14) stasiun yang tidak dilewati ditandai TIDAK_LEWAT = YA (engine, tanpa pengisi lapis 3),
# sehingga unit tidak lagi masuk stasiun itu (cek kapasitas unit, memo output per jam lini). Jam, energi, reject di sana tetap kosong.
TIDAK_LEWAT = {SB: [MIX, FIL], CR: [PLD], BB: [PLD], MK: [PLD]}
for p, ss in TIDAK_LEWAT.items():
    for s in ss: add(E + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
JM = {(CR, MIX): .0006, (CR, FIL): .0016, (CR, PCK): .0004, (CR, UJI): .00002,
      (BB, MIX): .0012, (BB, FIL): .0018, (BB, PCK): .0004, (BB, UJI): .00002,
      (SB, PLD): .001, (SB, PCK): .0001, (SB, UJI): .00001,
      (MK, MIX): .0015, (MK, FIL): .002, (MK, PCK): .0005, (MK, UJI): .00002}
for (p, s), v in JM.items(): add(K3 + 'JAM_MESIN_STD', ix(p=p, s=s), '*', v)
JO = {(CR, MIX): .004, (CR, FIL): .008, (CR, PCK): .006, (CR, UJI): .0008,
      (BB, MIX): .006, (BB, FIL): .009, (BB, PCK): .006, (BB, UJI): .0008,
      (SB, PLD): .004, (SB, PCK): .003, (SB, UJI): .0003,
      (MK, MIX): .007, (MK, FIL): .01, (MK, PCK): .008, (MK, UJI): .0008}
for (p, s), v in JO.items(): add(K3 + 'JAM_ORANG_STD', ix(p=p, s=s), '*', v)
REJ = {(CR, MIX): .005, (CR, FIL): .01, (CR, PCK): .003, (CR, UJI): .001,
       (BB, MIX): .003, (BB, FIL): .012, (BB, PCK): .004, (BB, UJI): .001,
       (SB, PLD): .02, (SB, PCK): .005, (SB, UJI): .001,
       (MK, MIX): .005, (MK, FIL): .01, (MK, PCK): .003, (MK, UJI): .002}
for (p, s), v in REJ.items(): add(K3 + 'REJECT_STASIUN', ix(p=p, s=s), '*', v)
add(K3 + 'TARIF_BORONG_L3', ix(s=PCK), '*', 45)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 24000)

# ---------------------------------------------------------------- resep (lapis 3 -> L2.E2.RESEP)
# Bulk: takaran isi x (1 + overfill) / rendemen. Sabun batangan tanpa bulk cair/bubuk: takaran dan rendemen kosong
# (sejak penjaga pembagi BP-SKEMA §13 BULK_PER_PCS = 0 bila rendemen kosong; dulu diisi takaran 0, rendemen 1).
for p, (tk, of, rd) in {CR: (.4, .015, .97), BB: (.5, .01, .98), MK: (.8, .012, .97)}.items():
    add(K3 + 'TAKARAN_ISI', ix(p=p), '*', tk); add(K3 + 'RENDEMEN_BULK', ix(p=p), '*', rd)
    if of: add(K3 + 'OVERFILL', ix(p=p), '*', of)
add(K3 + 'NOODLE_PCS', ix(p=SB), '*', .09)
for p, v in {CR: .004, BB: .002, SB: .0012, MK: .003}.items(): add(K3 + 'PEWANGI_PCS', ix(p=p), '*', v)
# kemasan primer satu harga untuk botol, pouch, dan refill: diisi dalam unit setara (harga PO 1.000 per unit setara), termasuk reject
for p, v in {CR: 1.62, BB: .61, MK: 1.11}.items(): add(K3 + 'KEMASAN_PCS', ix(p=p), '*', v)
for p, v in {CR: 1.01, SB: 1.02, MK: 1.01}.items(): add(K3 + 'LABEL_PCS', ix(p=p), '*', v)   # sabun batangan: pembungkus cetak dihitung label; pouch bubuk tercetak
for p, v in {CR: 24, BB: 12, SB: 144, MK: 12}.items(): add(K3 + 'PCS_PER_KARTON', ix(p=p), '*', v)
for p, v in {SB: .085}.items(): add(K3 + 'BERAT_BATANG_STD', ix(p=p), '*', v)
for p, v in {CR: .005, SB: .04}.items(): add(K3 + 'REWORK_L3', ix(p=p), '*', v)      # regrind sabun dan bulk salah isi dipakai ulang
for m, v in {BLK: .01, NDL: .015, PWG: .02, KMS: .005, LBL: .01, KRT: .005}.items(): add(K3 + 'SELISIH_PAKAI_STD', ix(m=m), '*', v)
for m in M: add(E + 'BASIS_PAKAI', ix(m=m), '*', BASIS_PAKAI[m])        # engine tanpa pengisi lapis 3

# ---------------------------------------------------------------- harga bahan (lapis 3 -> HARGA_LANDED -> L2.E2.HARGA_LOKAL), stok
PO = {BLK: (11000, 11000, 11600), NDL: (21000, 21500, 21500), PWG: (240000,) * 3, KMS: (1000,) * 3, LBL: (150,) * 3, KRT: (6000,) * 3}
ANGKUT = {BLK: 250, NDL: 300, PWG: 2000, KMS: 15, LBL: 2, KRT: 60}
POT = {BLK: .005, NDL: 0, PWG: 0, KMS: .01, LBL: 0, KRT: 0}
SUSUT = {BLK: .003, NDL: .002, PWG: .001, KMS: 0, LBL: 0, KRT: .002}
HSTOK = {BLK: 20, NDL: 25, PWG: 45, KMS: 30, LBL: 30, KRT: 20}
for m in M:
    bulanan(K3 + 'HARGA_PO', ix(m=m), list(PO[m])); add(K3 + 'ONGKOS_ANGKUT', ix(m=m), '*', ANGKUT[m])
    if POT[m]: add(K3 + 'POTONGAN_LOT', ix(m=m), '*', POT[m])
    if SUSUT[m]: add(K3 + 'SUSUT_TERIMA', ix(m=m), '*', SUSUT[m])
    add(K3 + 'HARI_STOK', ix(m=m), '*', HSTOK[m])

# ---------------------------------------------------------------- energi (lapis 3)
EN = {(CR, MIX, 'listrik'): .05, (CR, MIX, 'uap'): .3, (CR, FIL, 'listrik'): .02, (CR, PCK, 'listrik'): .005, (CR, UJI, 'listrik'): .001,
      (BB, MIX, 'listrik'): .08, (BB, FIL, 'listrik'): .03, (BB, PCK, 'listrik'): .005, (BB, UJI, 'listrik'): .001,
      (SB, PLD, 'listrik'): .02, (SB, PLD, 'uap'): .02, (SB, PCK, 'listrik'): .002, (SB, UJI, 'listrik'): .0005,
      (MK, MIX, 'listrik'): .08, (MK, MIX, 'uap'): .5, (MK, FIL, 'listrik'): .03, (MK, PCK, 'listrik'): .005, (MK, UJI, 'listrik'): .001}
for (p, s, j), v in EN.items(): add(K3 + 'ENERGI_STD', ix(p=p, s=s, j=j), '*', v)
for j, v in {'listrik': 1450, 'uap': 450}.items(): add(K3 + 'HARGA_ENERGI_L3', ix(j=j), '*', v)

# ---------------------------------------------------------------- stok jadi dan proses (lapis 3)
for p, v in {CR: 15, BB: 15, SB: 20, MK: 7}.items(): add(K3 + 'HARI_FG', ix(p=p), '*', v)
for p, v in {CR: 2, BB: 1, SB: 2, MK: 2}.items(): add(K3 + 'HARI_BDP', ix(p=p), '*', v)
for p, v in {CR: .002, BB: .003, SB: .002, MK: .001}.items(): add(K3 + 'HAPUS_PCT', ix(p=p), '*', v)
for p, v in {CR: 400, BB: 350, SB: 300, MK: 150}.items(): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)   # engine tanpa pengisi lapis 3

# ---------------------------------------------------------------- overhead pabrik (engine; porsi variabel lewat lapis 3)
add(E + 'PORSI_BERSAMA', '', '*', 1)
for k, v in {'LISTRIK': 40e6, 'AIR': 15e6, 'PEML_MESIN': 25e6, 'PEML_BANG': 8e6, 'RT_PABRIK': 8e6, 'MUTU': 20e6, 'ASURANSI_PABRIK': 6e6}.items():
    add(E + f'POOL_{k}_DASAR', '', '*', int(v))
for k, v in {'LISTRIK': 20000, 'AIR': 6000, 'PEML_MESIN': 10000}.items(): add(E + f'POOL_{k}_TARIF', '', '*', v)
for g, v in {'listrik pabrik': .5, 'air dan utilitas': .4, 'pemeliharaan mesin': .3}.items(): add(K3 + 'POOL_VAR_L3', ix(g=g), '*', v)

# ---------------------------------------------------------------- lapis umum: SDM
SDM = {  # hc, gaji, tunjangan, lembur
 'LANGSUNG': (50, 4300000, 400000, .08), 'TIDAK_LANGSUNG': (16, 4100000, 300000, .05), 'STAF_PABRIK': (8, 8500000, 1200000, None),
 'JUAL': (12, 6000000, 1500000, None), 'UMUM': (10, 9000000, 2000000, None)}
for k, (hc, gp, tj, lb) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
    if lb: add('L1.9.LEMBUR_PCT', ix(k=k), '*', lb)
    add('L1.9.FAKTOR_THR', ix(k=k), '*', 1); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', 1)
for i, v in [('BULAN_THR', 3), ('BULAN_BONUS', 12), ('TARIF_KES', .04), ('BATAS_KES', 12000000), ('TARIF_JHT', .037), ('TARIF_JKK', .0054), ('TARIF_JKM', .003),
             ('TARIF_JP', .02), ('BATAS_JP', 10000000), ('HARI_BAYAR_GAJI', 5), ('HARI_BAYAR_BPJS', 10)]:
    add('L1.9.' + i, '', '*', v)
add('L1.12.HARI_AKRUAL', '', '*', 5)
add('L1.9.IMBALAN_KERJA', '', '*', 8000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 10000000)

# ---------------------------------------------------------------- lapis umum: beban jual dan umum
add('L1.10.SEWA_KANTOR_DASAR', ix(d=DEPT), '*', 12000000)
add('L1.10.PROFESIONAL_DASAR', ix(d=DEPT), '*', 20000000)      # termasuk notifikasi kosmetik dan sertifikasi halal
add('L1.10.ATK_DASAR', ix(d=DEPT), '*', 3000000)
for c, v in {RTL: 250, DST: 150, MKL: 200, DRG: 900}.items(): add('L1.8.KIRIM_UNIT', ix(c=c), '*', v)
add('L1.8.KOMISI_PCT', ix(c=DRG), '*', .05)                    # komisi lokapasar
add('L1.8.PROMOSI_DASAR', '', '*', 90000000)
add('L1.8.LISTING', ix(c=RTL), '*', 15000000)

# ---------------------------------------------------------------- lapis umum: modal kerja dan pajak
for c, (dso, ck) in {RTL: (45, .01), DST: (30, .01), MKL: (45, .005), DRG: (7, 0)}.items():
    add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
    if ck: add('L1.14.CKPN_PCT', ix(c=c), '*', ck)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 20)
add('L1.13.TARIF_PPN', '', '*', .11); add('L1.13.PORSI_PPN_MASUKAN', '', '*', .9); add('L1.13.TARIF_PPH', '', '*', .22)
for t in T:
    add('L1.13.KOREKSI', '', t, 4000000); add('L1.13.PPH25', '', t, 40000000); add('L1.15.PDPT_BUNGA', '', t, 500000)
add('L1.15.LAIN_LAIN', '', '2027-02', 2000000)
add('L1.13.DIVIDEN', '', '2027-03', 400000000)

# ---------------------------------------------------------------- lapis umum: aset tetap, sewa, pendanaan
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tuj); add('L1.11.UMUR', ix(a=a), '*', umur)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a), '*', sisa)
    if tgl: add('L1.11.TGL', ix(a=a), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a), '*', harga); add('L1.11.AKUM_AWAL', ix(a=a), '*', akum)
add('L1.11.CAPEX', ix(a='mesin filling tambahan'), '2027-02', 350000000)
add('L1.11.BULAN_SIAP', ix(a='mesin filling tambahan'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan distribusi'), '*', '2027-03')
add('L1.11.HASIL_JUAL', ix(a='kendaraan distribusi'), '2027-03', 250000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 24); add('L1.12.DISKONTO', ix(l=SEWA), '*', .12)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 12000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 36000000); add('L1.12.MASA_MANFAAT', '', '*', 12)
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
add('L1.12.BUNGA_PCT', ix(f='kredit investasi'), '*', .11); add('L1.12.BUNGA_PCT', ix(f='rekening koran'), '*', .14)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-02', 250000000)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 40000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 2000000000)
add('L1.12.KAS_MIN', '', '*', 600000000)
W('isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal 31 Des 2026 dan neraca saldo pembuka
SA = []
def sa(i, idx, v): SA.append([i, idx, num(v)])
KAS = 1500000000
sa('L1.15.KAS', '', KAS)
PIUT = {RTL: 2000000000, DST: 1300000000, MKL: 600000000, DRG: 80000000}
CK = {RTL: .01, DST: .01, MKL: .005, DRG: 0}
for c in C:
    sa('L1.14.PIUTANG', ix(c=c), PIUT[c])
    if CK[c]: sa('L1.14.CKPN_SALDO', ix(c=c), PIUT[c] * CK[c])
STOK_M = {BLK: (60000, 11300), NDL: (16000, 21300), PWG: (1000, 242000), KMS: (100000, 1005), LBL: (300000, 151), KRT: (2500, 6050)}
for m, (q, h) in STOK_M.items():
    if q: sa(E + 'STOK_UNIT', ix(m=m), q); sa(E + 'SALDO_BAHAN', ix(m=m), q * h)
JADI = {CR: (30000, 10500, 40000000), BB: (24000, 9800, 20000000), SB: (130000, 3200, 25000000), MK: (5000, 16000, 15000000)}  # unit, biaya per unit, saldo WIP
for p, (q, h, w) in JADI.items(): sa(E + 'SALDO_WIP', ix(p=p), w); sa(E + 'STOK_JADI_UNIT', ix(p=p), q); sa(E + 'SALDO_JADI', ix(p=p), q * h)
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    sa('L1.11.HARGA', ix(a=a), harga); sa('L1.11.AKUM', ix(a=a), akum); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 2000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 12000000); sa('L1.12.AKRUAL', '', 20000000); sa('L1.12.PROVISI', '', 0)
UB, UL = 1900000000, 400000000
sa('L1.14.UTANG_BAHAN', '', UB); sa('L1.14.UTANG_LAIN', '', UL)
UT = {}
for k, (hc, gp, tj, lb) in SDM.items():
    bln = hc * (gp + tj)
    g_, b_, t_ = round(bln * 5 / 31, -5), round(bln * .1, -5), round(bln * 9 / 12, -5)
    sa('L1.9.UTANG_GAJI', ix(k=k), g_); sa('L1.9.UTANG_BPJS', ix(k=k), b_); sa('L1.9.UTANG_THR', ix(k=k), t_); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
    UT[k] = (g_, b_, t_)
LIMB, PPN = 300000000, 120000000
sa('L1.9.LIAB_IMBALAN', '', LIMB); sa('L1.13.SALDO_PPN', '', PPN); sa('L1.13.UTANG_PPH', '', 0); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0)
MODAL = 4000000000
sa('L1.13.MODAL', '', MODAL); sa('L1.13.AKUM_OCI', '', 0)
d = dict(KAS=KAS, PIUTANG=sum(PIUT.values()), CKPN=-sum(PIUT[c] * CK[c] for c in C), PREPAID=12000000,
         PERS_BAHAN=sum(q * h for q, h in STOK_M.values()), PERS_WIP=sum(w for _, _, w in JADI.values()), PERS_JADI=sum(q * h for q, h, _ in JADI.values()),
         ASET_TETAP=sum(v[3] for v in AS.values()), AKUM=-sum(v[4] for v in AS.values()), UTANG_USAHA=-UB, UTANG_LAIN=-UL, AKRUAL=-20000000,
         UTANG_THR=-sum(v[2] for v in UT.values()), UTANG_GAJI=-sum(v[0] for v in UT.values()), UTANG_BPJS=-sum(v[1] for v in UT.values()),
         LIAB_IMBALAN=-LIMB, UTANG_PPN=-PPN, UTANG_BANK=-2000000000, MODAL=-MODAL)
d = {k: F(str(v)) if isinstance(v, float) else F(v) for k, v in d.items()}
d['SALDO_LABA'] = -sum(d.values())                          # saldo laba sebagai penyeimbang neraca pembuka
sa('L1.13.SALDO_LABA', '', -d['SALDO_LABA'])
W('saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W('tb_awal.csv', ['akun', 'nilai'], [[k, num(v)] for k, v in d.items()])
assert sum(d.values()) == 0
print('isian', len(IS), 'saldo awal', len(SA), 'saldo laba awal', num(-d['SALDO_LABA']))
