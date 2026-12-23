"""Masukan REKAAN PRD-60 (industri dirgantara dan pertahanan rekaan yang mengakui pendapatan kontrak sepanjang waktu:
kontrak produksi serial, kontrak sistem pertahanan, kontrak purna jual dan perawatan), tiga bulan BP Jan-Mar 2027.

Pakai: python3 tulis_masukan.py [folder keluaran]   (baku: /home/claude/backtest/PRD-60/masukan)
Lapis umum berangkat dari masukan OPS-46 (struktur sama, anggota dan besaran disesuaikan). Isian engine E7 dan lapis khusus ditulis baru.
Isian ditaruh di lapis paling khusus: sel engine yang punya pengisi lapis 3 (masuk_ke) tidak diisi langsung.
Saldo pembuka kontrak berjalan diturunkan dari rencana anggaran di skrip ini (dibulatkan ke rupiah).
Semua angka REKAAN. Tanpa nama perusahaan, orang, merek, atau kota.
"""
import csv, os, sys
from fractions import Fraction as F

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/PRD-60/masukan'
os.makedirs(OUT, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HARI = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
K, E = 'L3.PRD60.', 'L2.E7.'


def W(nama, kepala, baris):
    with open(os.path.join(OUT, nama), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(kepala); w.writerows(baris)


def num(v):
    if isinstance(v, str): return v
    v = F(str(v)) if isinstance(v, float) else F(v)
    if v.denominator == 1: return str(v.numerator)
    return f'{float(v):.12f}'.rstrip('0').rstrip('.')


ix = lambda **kw: '|'.join(f'{k}={v}' for k, v in kw.items())
Q = lambda v: F(str(v)) if isinstance(v, float) else F(v)

# ---------------------------------------------------------------- anggota
R = ['kontrak produksi serial', 'kontrak sistem pertahanan', 'kontrak purna jual dan perawatan']
SRL, PTH, MRO = R
I = ['rekayasa kontrak', 'produksi dan integrasi', 'uji penerimaan']
RKY, PRO, UJI = I
C = ['pelanggan pemerintah', 'pelanggan komersial dan ekspor']
GOV, KOM = C
M = ['bahan baku dan komponen long-lead', 'elektronik dan avionik', 'suku cadang dan komponen purna jual']
BHN, AVI, SCD = M
S = ['mesin perkakas dan oven komposit', 'fasilitas uji']
MSN, FUJ = S
G = ['sdm tidak langsung', 'staf program', 'penyusutan fasilitas', 'kantor program', 'utilitas lini rakit', 'pemeliharaan mesin', 'keselamatan kerja',
     'asuransi program', 'pengamanan fasilitas', 'inspeksi mutu']                    # urutan mengikuti SUSUN_g engine
BASIS_UPAH = {RKY: 'BULANAN', PRO: 'JAM', UJI: 'BULANAN'}                              # engine L2.E7.BASIS_UPAH: tidak ada pengisi lapis 3
PEMILIK = {SRL: KOM, PTH: GOV, MRO: GOV}
KLP = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
# aset: tujuan, umur bulan, tgl perolehan, harga awal, akum awal, nilai sisa
AS = {
 'mesin perkakas lima sumbu': ('PABRIK', 120, '2021-01', 14400000000, 8640000000, 0),
 'oven komposit': ('PABRIK', 120, '2023-01', 6000000000, 2400000000, 0),
 'sel uji getaran baru': ('PABRIK', 96, None, 0, 0, 120000000),
 'kendaraan operasional pabrik': ('PABRIK', 60, '2022-01', 330000000, 300000000, 30000000),
 'kendaraan pemasaran': ('JUAL', 96, '2023-01', 240000000, 96000000, 48000000),
 'peralatan kantor': ('UMUM', 36, '2025-07', 60000000, 30000000, 0),
}
SEWA = 'hanggar dan gudang komponen'
DEPT = ['keuangan', 'SDM dan umum']

ang = [['r', 'E7', r, ''] for r in R] + [['i', 'E7', i, f'{E}BASIS_UPAH={BASIS_UPAH[i]}'] for i in I]
ang += [['c', 'E7', c, ''] for c in C] + [['m', 'E7', m, ''] for m in M] + [['s', 'E7', s, ''] for s in S] + [['g', 'E7', g, ''] for g in G]
ang += [['k', 'L1', k, ''] for k in KLP] + [['u', 'L1', u, ''] for u in ('PABRIK', 'JUAL', 'UMUM')] + [['d', 'L1', d, ''] for d in DEPT]
for a, v in AS.items(): ang.append(['a', 'L1', a, f'L1.11.TUJUAN={v[0]}'])
ang += [['l', 'L1', SEWA, 'L1.12.TUJUAN_SEWA=PABRIK'], ['f', 'L1', 'kredit investasi', 'L1.12.JENIS=BERJANGKA'], ['f', 'L1', 'rekening koran', 'L1.12.JENIS=REVOLVER']]
W('anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)
W('periode.csv', ['periode', 'hari_kalender', 'status'], [[t, HARI[t], 'BP'] for t in T])

IS = []
def add(i, idx, per, v): IS.append([i, idx, per, num(v)])
def bulanan(i, idx, vs):
    if len(set(vs)) == 1: add(i, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v != 0: add(i, idx, t, v)

# ---------------------------------------------------------------- lapis umum: kalender, indeks, kurs
add('L1.1.STATUS', '', '*', 'BP')
for t, v in zip(T, (6, 5, 6)): add('L1.1.HARI_LIBUR', '', t, v)
for t, v in zip(T, (.004, .003, .005)): add('L1.1.INFLASI', '', t, v)
add('L1.1.NAIK_UPAH', '', '2027-01', .06)
KURS = (16200, 16350, 16300)
for t, v in zip(T, KURS): add('L1.1.KURS', '', t, v)

# ---------------------------------------------------------------- lapis umum: SDM
SDM = {'LANGSUNG': (45, 7500000, 1000000, .15), 'TIDAK_LANGSUNG': (24, 8000000, 1200000, .1), 'STAF_PABRIK': (14, 14000000, 2000000, 0),
       'JUAL': (6, 12000000, 2000000, 0), 'UMUM': (12, 14000000, 2500000, 0)}
for k, (hc, gp, tj, lb) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
    if lb: add('L1.9.LEMBUR_PCT', ix(k=k), '*', lb)
    add('L1.9.FAKTOR_THR', ix(k=k), '*', 1); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', .5 if k in ('LANGSUNG', 'TIDAK_LANGSUNG') else 1)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 45000)          # jam teknisi kontrak untuk item berbasis JAM (produksi dan integrasi)
for i, v in [('BULAN_THR', 3), ('BULAN_BONUS', 2), ('TARIF_KES', .04), ('BATAS_KES', 12000000), ('TARIF_JHT', .037), ('TARIF_JKK', .0089), ('TARIF_JKM', .003),
             ('TARIF_JP', .02), ('BATAS_JP', 10000000), ('HARI_BAYAR_GAJI', 5), ('HARI_BAYAR_BPJS', 10)]:
    add('L1.9.' + i, '', '*', v)
add('L1.12.HARI_AKRUAL', '', '*', 6)
add('L1.9.IMBALAN_KERJA', '', '*', 20000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 35000000)
add('L1.9.UKUR_ULANG', '', '2027-03', 15000000)

# ---------------------------------------------------------------- lapis umum: beban jual dan umum
for d, i, v in [('keuangan', 'SEWA_KANTOR', 30000000), ('SDM dan umum', 'UTIL_KANTOR', 8000000), ('SDM dan umum', 'KOMUNIKASI', 6000000), ('SDM dan umum', 'ATK', 3000000),
                ('keuangan', 'PERJALANAN', 15000000), ('keuangan', 'PROFESIONAL', 35000000), ('SDM dan umum', 'IZIN', 6000000), ('keuangan', 'TI', 18000000),
                ('SDM dan umum', 'TI', 4000000), ('keuangan', 'BANK', 3000000)]:
    add(f'L1.10.{i}_DASAR', ix(d=d), '*', v)
add('L1.18.BIAYA_BERSAMA', '', '*', 60000000); add('L1.18.PORSI_ENTITAS', '', '*', .25)
add('L1.8.PROMOSI_DASAR', '', '*', 25000000)
for t in T: add('L1.8.LISTING', ix(c=KOM), t, 6000000)     # pameran dan katalog pemasok
add('L1.8.KOMISI_PCT', ix(c=KOM), '*', .01)

# ---------------------------------------------------------------- lapis umum: modal kerja dan pajak
for c, (dso, ck, ppn) in {GOV: (45, .005, 1), KOM: (40, .01, .4)}.items():   # sebagian penjualan komersial diekspor (tanpa PPN)
    add('L1.14.DSO', ix(c=c), '*', dso); add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 25)
for t, v in zip(T, (150000000, 120000000, 180000000)): add('L1.14.UM_PEMASOK', '', t, v)
add('L1.13.TARIF_PPN', '', '*', .11); add('L1.13.PORSI_PPN_MASUKAN', '', '*', .85); add('L1.13.TARIF_PPH', '', '*', .22)
for t, tg in zip(T, (20000000, 18000000, 10000000)):
    add('L1.13.KOREKSI', '', t, 12000000); add('L1.13.PPH25', '', t, 60000000); add('L1.15.PDPT_BUNGA', '', t, 3000000)
    add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, tg)
add('L1.13.BAYAR_PPH29', '', '2027-03', 40000000)
add('L1.15.LAIN_LAIN', '', '2027-02', 5000000)
add('L1.12.PROVISI_BEBAN', '', '2027-01', 8000000); add('L1.12.PROVISI_PAKAI', '', '2027-03', 5000000)
add('L1.13.DIVIDEN', '', '2027-03', 600000000)

# ---------------------------------------------------------------- lapis umum: aset tetap, sewa, pendanaan
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tuj); add('L1.11.UMUR', ix(a=a), '*', umur)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a), '*', sisa)
    if tgl: add('L1.11.TGL', ix(a=a), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a), '*', harga); add('L1.11.AKUM_AWAL', ix(a=a), '*', akum)
add('L1.11.CAPEX', ix(a='sel uji getaran baru'), '2027-01', 1200000000)
add('L1.11.CAPEX', ix(a='sel uji getaran baru'), '2027-02', 600000000)
add('L1.11.BULAN_SIAP', ix(a='sel uji getaran baru'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional pabrik'), '*', '2027-03')
add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional pabrik'), '2027-03', 45000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 36); add('L1.12.DISKONTO', ix(l=SEWA), '*', .11)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 45000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 60000000); add('L1.12.MASA_MANFAAT', '', '*', 12); add('L1.12.SISA_MASA_AWAL', '', '*', 3)
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
add('L1.12.BUNGA_PCT', ix(f='kredit investasi'), '*', .1); add('L1.12.BUNGA_PCT', ix(f='rekening koran'), '*', .12)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-01', 1000000000)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 200000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 12000000000)
add('L1.12.KAS_MIN', '', '*', 1500000000)

# ---------------------------------------------------------------- lapis khusus dan engine: kontrak
add(K + 'PEMILIK_R1', '', '*', PEMILIK[SRL]); add(K + 'PEMILIK_R2', '', '*', PEMILIK[PTH]); add(K + 'PEMILIK_R3', '', '*', PEMILIK[MRO])
TTD = {SRL: '2025-10', PTH: '2025-04', MRO: '2027-01'}
SERAH = {SRL: '2027-12', PTH: '2028-06', MRO: '2027-03'}
NOMINAL = {SRL: 52000000000, PTH: 30000000000, MRO: 11000000000}
TARIF_DENDA, BATAS_DENDA = {SRL: .0005, PTH: .001, MRO: .001}, {SRL: .05, PTH: .05, MRO: .05}
TERLAMBAT = {SRL: (0, 0, 0), PTH: (30, 40, 40), MRO: (0, 0, 0)}     # kontrak pertahanan: uji kualifikasi mundur, estimasi diperbarui Feb
for r in R:
    add(K + 'BULAN_TTD', ix(r=r), '*', TTD[r]); add(K + 'BULAN_SERAH', ix(r=r), '*', SERAH[r])
    add(K + 'HARGA_NOMINAL', ix(r=r), '*', NOMINAL[r])
    add(K + 'TARIF_DENDA_HARI', ix(r=r), '*', TARIF_DENDA[r]); add(K + 'BATAS_DENDA', ix(r=r), '*', BATAS_DENDA[r])
    bulanan(K + 'HARI_TERLAMBAT', ix(r=r), TERLAMBAT[r])
neto = lambda r, h: Q(NOMINAL[r]) - min(Q(BATAS_DENDA[r]), h * Q(TARIF_DENDA[r])) * NOMINAL[r]
TERMIN = {SRL: (.07, .07, .08), PTH: (.04, .05, .05), MRO: (.15, .35, .5)}
UM = {SRL: .1, PTH: .15, MRO: .2}
RET = {SRL: 0, PTH: .05, MRO: .05}
GAR = {SRL: .015, PTH: .02, MRO: .01}
OVR = {SRL: .02, PTH: .06, MRO: 0}
for r in R:
    bulanan(K + 'TERMIN_KONTRAK', ix(r=r), TERMIN[r]); add(K + 'UM_KONTRAK', ix(r=r), '*', UM[r])
    if RET[r]: add(K + 'RETENSI_KONTRAK', ix(r=r), '*', RET[r])
    add(K + 'GARANSI_KONTRAK', ix(r=r), '*', GAR[r])
    if OVR[r]: add(K + 'OVERRUN_KONTRAK', ix(r=r), '*', OVR[r])
add(K + 'BIAYA_PERBAIKAN_GARANSI', ix(r=SRL), '2027-02', 40000000); add(K + 'BIAYA_PERBAIKAN_GARANSI', ix(r=SRL), '2027-03', 30000000)
add(K + 'BIAYA_PERBAIKAN_GARANSI', ix(r=PTH), '2027-03', 25000000)

# anggaran: volume, koefisien bahan, harga anggaran, upah dan alat per satuan, overhead
VOL = {SRL: {RKY: 150, PRO: 48, UJI: 48}, PTH: {RKY: 400, PRO: 20, UJI: 40}, MRO: {RKY: 10, PRO: 12, UJI: 12}}
KOEF = {PRO: {BHN: 1, AVI: 1, SCD: 4}}
HRAP = {BHN: 320000000, AVI: 190000000, SCD: 9000000}
UPAH_U = {SRL: {RKY: 9000000, PRO: 30000000, UJI: 3000000}, PTH: {RKY: 9500000, PRO: 32000000, UJI: 3200000}, MRO: {RKY: 9000000, PRO: 28000000, UJI: 3000000}}
ALAT_U = {SRL: {RKY: 500000, PRO: 30000000, UJI: 9000000}, PTH: {RKY: 500000, PRO: 32000000, UJI: 10000000}, MRO: {RKY: 500000, PRO: 25000000, UJI: 9000000}}
RAP_OVH = {SRL: 6000000000, PTH: 4000000000, MRO: 600000000}
for r in R:
    for i in I:
        add(K + 'VOL_ITEM', ix(r=r, i=i), '*', VOL[r][i])
        add(K + 'JAM_ANGGARAN_UNIT', ix(r=r, i=i), '*', UPAH_U[r][i]); add(K + 'ALAT_ANGGARAN_UNIT', ix(r=r, i=i), '*', ALAT_U[r][i])
    add(K + 'OVERHEAD_ANGGARAN', ix(r=r), '*', RAP_OVH[r])
for i, d in KOEF.items():
    for m, v in d.items(): add(K + 'KOEF_BAHAN', ix(i=i, m=m), '*', v)
for m, v in HRAP.items(): add(K + 'HARGA_ANGGARAN_BAHAN', ix(m=m), '*', v)
BSR = {(r, i): sum(Q(KOEF.get(i, {}).get(m, 0)) * HRAP[m] for m in M) + UPAH_U[r][i] + ALAT_U[r][i] for r in R for i in I}

# kurva penyelesaian bulanan dan posisi pembuka
KUM0 = {SRL: {RKY: .85, PRO: .35, UJI: .30}, PTH: {RKY: .7, PRO: .45, UJI: .25}, MRO: {RKY: 0, PRO: 0, UJI: 0}}
KURVA = {SRL: {RKY: (.03, .03, .02), PRO: (.06, .08, .08), UJI: (.04, .07, .08)},
         PTH: {RKY: (.05, .05, .04), PRO: (.05, .07, .07), UJI: (.03, .06, .06)},
         MRO: {RKY: (.5, .5, 0), PRO: (.2, .45, .35), UJI: (0, .4, .6)}}
for r in R:
    for i in I: bulanan(K + 'KURVA_PENYELESAIAN', ix(r=r, i=i), KURVA[r][i])

# bahan: harga beli lokal dan impor, selisih pakai, hari stok, usang
bulanan(K + 'HARGA_LOKAL_M', ix(m=BHN), (325000000, 328000000, 328000000))
bulanan(K + 'HARGA_USD_M', ix(m=AVI), (12000, 12000, 12200))
bulanan(K + 'HARGA_LOKAL_M', ix(m=SCD), (9200000, 9200000, 9300000))
add(K + 'KURS_CATAT', '', '*', 16000)
for m, (sp, dio) in {BHN: (.03, 30), AVI: (.01, 45), SCD: (.05, 60)}.items():
    add(K + 'SELISIH_PAKAI_M', ix(m=m), '*', sp); add(K + 'DIO_BAHAN_M', ix(m=m), '*', dio)
add(K + 'USANG_BAHAN_M', ix(m=SCD), '*', .03)

# subkon dan sewa
add(K + 'PORSI_SUBKON_RI', ix(r=PTH, i=UJI), '*', .25); add(K + 'HARGA_SUBKON_RI', ix(r=PTH, i=UJI), '*', 14000000)
add(K + 'PORSI_SUBKON_RI', ix(r=SRL, i=PRO), '*', .1); add(K + 'HARGA_SUBKON_RI', ix(r=SRL, i=PRO), '*', 62000000)

# sumber daya produksi
UNIT, SHIFT, JSH, HENTI = {MSN: 4, FUJ: 2}, {MSN: 2, FUJ: 2}, {MSN: 7, FUJ: 6.5}, {MSN: .1, FUJ: .15}
JSD = {(PRO, MSN): 120, (PRO, FUJ): 10, (UJI, FUJ): 30, (RKY, MSN): 1}
for s in S:
    add(K + 'UNIT_ALAT', ix(s=s), '*', UNIT[s]); add(K + 'SHIFT_ALAT', ix(s=s), '*', SHIFT[s]); add(K + 'JAM_SHIFT_ALAT', ix(s=s), '*', JSH[s])
    add(K + 'HENTI_ALAT', ix(s=s), '*', HENTI[s])
for (i, s), v in JSD.items(): add(K + 'JAM_ALAT_ITEM', ix(i=i, s=s), '*', v)
add(K + 'PORSI_SEWA_ALAT', ix(s=MSN), '*', .2); add(K + 'TARIF_SEWA_ALAT', ix(s=MSN), '*', 350000)

# tenaga kerja
add(K + 'JAM_ORANG_HARI', '', '*', 8)
JOU = {RKY: 120, PRO: 400, UJI: 40}
for i, v in JOU.items(): add(K + 'JAM_ORANG_ITEM', ix(i=i), '*', v)

# pool biaya program, bagian dasar (lapis 3) dan tarif mengikuti kegiatan (engine)
for k3, v in [('KANTOR_LAP', 60000000), ('UTIL_LAP', 50000000), ('PEML_ALAT', 30000000), ('KESELAMATAN', 20000000), ('ASURANSI_PROGRAM', 40000000),
              ('PENGAMANAN', 35000000), ('UJI_MUTU', 20000000)]:
    add(K + k3, '', '*', v)
add(K + 'KAP_NORMAL_PABRIK', '', '*', .85)
add(K + 'PORSI_BERSAMA_E7', '', '*', 1)
add(K + 'PORSI_KAPITAL_PENG', '', '*', .15); add(K + 'MASA_AMORT_PENG', '', '*', 60)
bulanan(E + 'POOL_UTIL_LAP_TARIF', '', (60000, 60000, 62000))
bulanan(E + 'POOL_PEML_ALAT_TARIF', '', (25000, 25000, 25000))
bulanan(E + 'POOL_UJI_MUTU_TARIF', '', (.002, .002, .0025))
for g, v in {'sdm tidak langsung': .3, 'utilitas lini rakit': .5, 'pemeliharaan mesin': .4, 'inspeksi mutu': .5}.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
for r, v in {SRL: 3000, PTH: 2500, MRO: 800}.items(): add(E + 'LUAS_LOKASI', ix(r=r), '*', v)
# engine tanpa pengisi lapis 3: overhead keterlambatan, mobilisasi tim perawatan, tender
add(E + 'OVH_TUNDA', ix(r=PTH), '2027-02', 120000000); add(E + 'OVH_TUNDA', ix(r=PTH), '2027-03', 150000000)
add(E + 'MOBIL_DEMOB', ix(r=MRO), '2027-01', 80000000)
add(E + 'NILAI_DITAWAR', ix(c=GOV), '2027-02', 40000000000); add(E + 'NILAI_DILEWATI', ix(c=GOV), '2027-03', 15000000000)
add(E + 'NILAI_DITAWAR', ix(c=KOM), '2027-03', 20000000000)
for c, (w, tl, aw) in {GOV: (.25, .0005, .004), KOM: (.4, .0004, .003)}.items():
    add(E + 'WIN_RATE', ix(c=c), '*', w); add(E + 'TARIF_TELAAH', ix(c=c), '*', tl); add(E + 'TARIF_AWAL', ix(c=c), '*', aw)
W('isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal 31 Des 2026 dan neraca saldo pembuka
SA = []
def sa(i, idx, v): SA.append([i, idx, num(v)])
KAS = 7000000000
sa('L1.15.KAS', '', KAS)
PIUT = {GOV: 6500000000, KOM: 4200000000}
CK = {GOV: .005, KOM: .01}
for c in C:
    sa('L1.14.PIUTANG', ix(c=c), PIUT[c]); sa('L1.14.CKPN_SALDO', ix(c=c), PIUT[c] * Q(CK[c])); sa('L1.14.UM_PELANGGAN', ix(c=c), 0)
# kontrak berjalan: posisi pembuka diturunkan dari rencana anggaran
BIAYA_LEBIH = {SRL: .02, PTH: .05}
TERMIN0 = {SRL: .36, PTH: .5}
PEML0 = {SRL: 300000000, PTH: 250000000}
tot = dict(ASET_KONTRAK=0, LIAB_KONTRAK=0, PIUTANG_RETENSI=0, UM_KONTRAK=0, PROVISI_PEMELIHARAAN=0)
for r in (SRL, PTH):
    nilai = neto(r, TERLAMBAT[r][0])
    bac = sum(VOL[r][i] * BSR[(r, i)] for i in I)
    ev = sum(VOL[r][i] * Q(KUM0[r][i]) * BSR[(r, i)] for i in I)
    prog = ev / bac
    biaya = round(ev * (1 + Q(BIAYA_LEBIH[r])) + RAP_OVH[r] * prog)
    eac = biaya + (bac - ev) * (1 + Q(OVR[r])) + RAP_OVH[r] * (1 - prog)
    pdpt = round(nilai * min(1, biaya / eac))
    termin = round(nilai * Q(TERMIN0[r]))
    um = round(Q(UM[r]) * (nilai - termin)); ret = round(Q(RET[r]) * termin); netk = pdpt - termin
    for i in I:
        if KUM0[r][i]: sa(E + 'KURVA_S_KUM', ix(r=r, i=i), KUM0[r][i])
    for k_, v in [('VO_SAH_KUM', 0), ('BUKU_PESANAN', round(nilai - pdpt)), ('EV_KUM', round(ev)), ('BIAYA_KUM', biaya), ('PDPT_KUM', pdpt), ('TERMIN_KUM', termin),
                  ('UM_SALDO', um), ('RETENSI_SALDO', ret), ('NETO_KONTRAK', netk), ('ASET_KONTRAK', max(netk, 0)), ('LIAB_KONTRAK', max(-netk, 0)),
                  ('PROVISI_PEML', PEML0[r]), ('RUGI_KONTRAK_SALDO', 0)]:
        sa(E + k_, ix(r=r), v)
    tot['ASET_KONTRAK'] += max(netk, 0); tot['LIAB_KONTRAK'] -= max(-netk, 0); tot['PIUTANG_RETENSI'] += ret; tot['UM_KONTRAK'] -= um
    tot['PROVISI_PEMELIHARAAN'] -= PEML0[r]
    print(f'{r}: nilai {float(nilai)/1e9:.2f} M, RAP {float(bac + RAP_OVH[r])/1e9:.2f} M, margin rencana {float(1 - (bac + RAP_OVH[r]) / nilai):.3f}, POC awal {float(biaya/eac):.3f}')
for k_ in ('VO_SAH_KUM', 'BUKU_PESANAN', 'EV_KUM', 'BIAYA_KUM', 'PDPT_KUM', 'TERMIN_KUM', 'UM_SALDO', 'RETENSI_SALDO', 'NETO_KONTRAK', 'ASET_KONTRAK', 'LIAB_KONTRAK',
           'PROVISI_PEML', 'RUGI_KONTRAK_SALDO'):
    sa(E + k_, ix(r=MRO), 0)
nil3 = neto(MRO, 0); rap3 = sum(VOL[MRO][i] * BSR[(MRO, i)] for i in I) + RAP_OVH[MRO]
print(f'{MRO}: nilai {float(nil3)/1e9:.2f} M, RAP {float(rap3)/1e9:.2f} M, margin rencana {float(1 - rap3 / nil3):.3f}')
STOK = {BHN: (8, 318000000), AVI: (12, 188000000), SCD: (100, 9000000)}
CAD = {BHN: 0, AVI: 0, SCD: 27000000}
for m, (q, h) in STOK.items():
    sa(E + 'STOK_UNIT', ix(m=m), q); sa(E + 'SALDO_MATERIAL', ix(m=m), q * h); sa(E + 'CAD_USANG_BAHAN', ix(m=m), CAD[m])
sa(E + 'SALDO_PENGEMBANGAN', '', 0)
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    sa('L1.11.HARGA', ix(a=a), harga); sa('L1.11.AKUM', ix(a=a), akum); sa('L1.11.ADP', ix(a=a), 0)
PINJ = 8000000000
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), PINJ); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
PREP, AKR, PROV = 15000000, 150000000, 40000000
sa('L1.12.PREPAID_SALDO', '', PREP); sa('L1.12.AKRUAL', '', AKR); sa('L1.12.PROVISI', '', PROV)
UB, UL, UMP = 4500000000, 450000000, 100000000
sa('L1.14.UTANG_BAHAN', '', UB); sa('L1.14.UTANG_LAIN', '', UL); sa('L1.14.UM_PEMASOK', '', UMP)
UT = {}
for k, (hc, gp, tj, lb) in SDM.items():
    bln = hc * (gp + tj)
    g_, b_, t_, o_ = round(bln * 5 / 31, -5), round(bln * .1, -5), round(bln * 9 / 12, -5), round(bln * .5 * 10 / 12, -5)
    sa('L1.9.UTANG_GAJI', ix(k=k), g_); sa('L1.9.UTANG_BPJS', ix(k=k), b_); sa('L1.9.UTANG_THR', ix(k=k), t_); sa('L1.9.UTANG_BONUS', ix(k=k), o_)
    UT[k] = (g_, b_, t_, o_)
LIMB, PPN, PPH, TANGG = 700000000, 250000000, 80000000, 20000000
sa('L1.9.LIAB_IMBALAN', '', LIMB); sa('L1.13.SALDO_PPN', '', PPN); sa('L1.13.UTANG_PPH', '', PPH); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', TANGG)
MODAL = 6000000000
sa('L1.13.MODAL', '', MODAL); sa('L1.13.AKUM_OCI', '', 0)
d = dict(KAS=KAS, PIUTANG=sum(PIUT.values()), CKPN=-sum(PIUT[c] * Q(CK[c]) for c in C), UM_BELI=UMP, PREPAID=PREP,
         PERS_MATERIAL=sum(q * h for q, h in STOK.values()), PENYISIHAN_PERS=-sum(CAD.values()),
         ASET_KONTRAK=tot['ASET_KONTRAK'], PIUTANG_RETENSI=tot['PIUTANG_RETENSI'],
         ASET_TETAP=sum(v[3] for v in AS.values()), AKUM=-sum(v[4] for v in AS.values()), ASET_PAJAK_TANGGUHAN=TANGG,
         UTANG_USAHA=-UB, UTANG_LAIN=-UL, AKRUAL=-AKR, UTANG_THR=-sum(v[2] for v in UT.values()), UTANG_GAJI=-sum(v[0] for v in UT.values()),
         UTANG_BPJS=-sum(v[1] for v in UT.values()), UTANG_BONUS=-sum(v[3] for v in UT.values()), LIAB_IMBALAN=-LIMB, UTANG_PPH=-PPH, UTANG_PPN=-PPN,
         UTANG_BANK=-PINJ, PROVISI=-PROV, LIAB_KONTRAK=tot['LIAB_KONTRAK'], UM_KONTRAK=tot['UM_KONTRAK'], PROVISI_PEMELIHARAAN=tot['PROVISI_PEMELIHARAAN'],
         PROVISI_RUGI_KONTRAK=0, MODAL=-MODAL)
d = {k: Q(v) for k, v in d.items()}
d['SALDO_LABA'] = -sum(d.values())                          # saldo laba sebagai penyeimbang neraca pembuka
sa('L1.13.SALDO_LABA', '', -d['SALDO_LABA'])
W('saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W('tb_awal.csv', ['akun', 'nilai'], [[k, num(v)] for k, v in d.items()])
assert sum(d.values()) == 0
print('isian', len(IS), 'saldo awal', len(SA), 'saldo laba awal', num(-d['SALDO_LABA']))
