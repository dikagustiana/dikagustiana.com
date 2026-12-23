"""Masukan REKAAN PRD-66 (pabrik rokok rekaan: kretek mesin, kretek lintingan tangan, rokok putih mesin; satuan pak),
tiga bulan BP Jan-Mar 2027.

Pakai: python3 tulis_masukan.py [folder keluaran]   (baku: /home/claude/backtest/PRD-66/masukan)
Lapis umum berangkat dari masukan PRD-03/PRD-24 (struktur sama, besaran disesuaikan). Isian engine dan lapis khusus ditulis baru.
Isian ditaruh di lapis paling khusus: sel engine yang punya pengisi lapis 3 (masuk_ke) tidak diisi langsung.
Tarif cukai, pajak rokok, PPN hasil tembakau, dan harga jual eceran adalah angka REKAAN, bukan aturan berlaku.
Semua angka REKAAN. Tanpa nama perusahaan, orang, merek, atau kota.
"""
import csv, os, sys
from fractions import Fraction as F

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/backtest/PRD-66/masukan'
os.makedirs(OUT, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
HARI = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
K3, E = 'L3.PRD66.', 'L2.E2.'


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
P = ['kretek mesin', 'kretek lintingan tangan', 'rokok putih mesin']
KM, KT, PM = P
C = ['distributor wilayah', 'grosir dan pengecer besar']
DST, GRS = C
S = ['racik dan saus', 'linting', 'kemas dan pita']
RCK, LNT, KMS = S
BASIS_UPAH = {RCK: 'BULANAN', LNT: 'BORONG', KMS: 'BULANAN'}
M = ['tembakau daun', 'cengkeh', 'saus dan perisa', 'kertas rokok dan filter', 'kemasan pak dan karton']
DAUN, CGK, SAUS, KRT, KEM = M
BASIS_PAKAI = {DAUN: 'MASUK', CGK: 'MASUK', SAUS: 'MASUK', KRT: 'PROSES', KEM: 'BAGUS'}
J = ['listrik pabrik']
G = ['SDM tidak langsung', 'staf pabrik', 'penyusutan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
     'rumah tangga pabrik', 'mutu dan sanitasi', 'asuransi pabrik']
KLP = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
DEPT = 'keuangan dan umum'
# aset: tujuan, umur bulan, tgl perolehan, harga awal, akum awal, nilai sisa
AS = {
 'mesin linting dan kemas': ('PABRIK', 120, '2021-01', 6000000000, 3600000000, 0),
 'gudang daun dan ruang racik': ('PABRIK', 240, '2019-01', 3000000000, 1200000000, 0),
 'mesin kemas tambahan': ('PABRIK', 96, None, 0, 0, 0),
 'kendaraan distribusi': ('JUAL', 96, '2023-01', 600000000, 240000000, 120000000),
 'peralatan kantor': ('UMUM', 36, '2025-07', 90000000, 45000000, 0),
}
SEWA = 'gudang pematangan daun'

ang = [['p', 'E2', p, ''] for p in P] + [['c', 'E2', c, ''] for c in C] + [['s', 'E2', s, ''] for s in S]
ang += [['m', 'E2', m, ''] for m in M] + [['j', 'E2', j, ''] for j in J] + [['g', 'E2', g, ''] for g in G]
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
for t, v in zip(T, (9, 8, 11)): add('L1.1.HARI_LIBUR', '', t, v)      # Minggu dan libur; Maret: hari raya dan cuti bersama
for t in T: add('L1.1.INFLASI', '', t, 0.003)
add('L1.1.NAIK_UPAH', '', '2027-01', 0.06)

# ---------------------------------------------------------------- penjualan (lapis 3)
# Februari puncak menjelang hari raya; Januari sepi sesudah stok akhir tahun distributor
VOL = {KM: ((330000, 480000, 430000), {DST: .7, GRS: .3}),
       KT: ((195000, 265000, 235000), {DST: .6, GRS: .4}),
       PM: ((60000, 82000, 76000), {DST: .8, GRS: .2})}
for p, (tot, porsi) in VOL.items():
    for c, q in porsi.items(): bulanan(K3 + 'VOL_PAK', ix(p=p, c=c), [round(v * q) for v in tot])
HRG = {KM: {DST: 13400, GRS: 13800}, KT: {DST: 8600, GRS: 8900}, PM: {DST: 16800, GRS: 17100}}
for p, hc in HRG.items():
    for c, v in hc.items(): add(K3 + 'HARGA_PAK', ix(p=p, c=c), '*', v)
add(K3 + 'HARGA_PAK', ix(p=KM, c=GRS), '2027-03', 14000)            # harga grosir kretek mesin naik sesudah hari raya
for c, v in {DST: .02, GRS: .01}.items(): add(K3 + 'DISKON_KANAL', ix(c=c), '*', v)
for (p, c), v in {(KM, DST): .002, (KM, GRS): .003, (KT, DST): .003, (KT, GRS): .004, (PM, DST): .004}.items(): add(K3 + 'RETUR_PAK', ix(p=p, c=c), '*', v)

# ---------------------------------------------------------------- cukai, pajak rokok, PPN hasil tembakau (lapis 3, angka rekaan)
ISI = {KM: 12, KT: 12, PM: 16}
for p in P: add(K3 + 'ISI_PAK', ix(p=p), '*', ISI[p])
for p, v in {KM: 720, KT: 250, PM: 760}.items(): add(K3 + 'TARIF_BATANG', ix(p=p), '*', v)
for p in P: add(K3 + 'PAJAK_ROKOK_PCT', ix(p=p), '*', .1)
add(K3 + 'PORSI_LUNAS_KELUAR', ix(p=PM), '*', .2)                    # varian rekaan: sebagian rokok putih dilunasi saat keluar pabrik
for p, v in {KM: .003, KT: .005, PM: .003}.items(): add(K3 + 'PITA_RUSAK', ix(p=p), '*', v)
for p, v in {KM: 20, KT: 20, PM: 25}.items(): add(K3 + 'HARI_PITA', ix(p=p), '*', v)
for p, v in {KM: .8, KT: .5, PM: .8}.items(): add(K3 + 'TUNDA_PCT', ix(p=p), '*', v)
for p in P: add(K3 + 'HARI_TUNDA', ix(p=p), '*', 60)
add(K3 + 'JAMINAN_PCT', '', '*', .015)
for p in P: add(K3 + 'REFUND_PCT', ix(p=p), '*', .5)
for p, v in {KM: 1250, KT: 900, PM: 1000}.items(): add(K3 + 'HJE_BATANG', ix(p=p), '*', v)
for p in P: add(K3 + 'TARIF_PPN_HT', ix(p=p), '*', .099)
add(K3 + 'NRV_PAK', ix(p=PM), '*', 12800)                            # rokok putih: harga dikurangi cukai keluar dan biaya jual, di bawah biaya per pak
for p, v in {KM: 13300, KT: 8300}.items(): add(K3 + 'NRV_PAK', ix(p=p), '*', v)

# ---------------------------------------------------------------- resep dan susut (lapis 3)
for p, v in {KM: .85, KT: 1.1, PM: .7}.items(): add(K3 + 'GRAM_BATANG', ix(p=p), '*', v)
for p, v in {KM: .25, KT: .3}.items(): add(K3 + 'PORSI_CENGKEH', ix(p=p), '*', v)    # rokok putih tanpa cengkeh
for p, v in {KM: .0003, KT: .0002, PM: .0004}.items(): add(K3 + 'SAUS_PAK', ix(p=p), '*', v)
for p in P: add(K3 + 'KERTAS_PAK', ix(p=p), '*', ISI[p])
for p in P: add(K3 + 'KEMASAN_PAK', ix(p=p), '*', 1.02)
for p, v in {KM: .03, KT: .04, PM: .03}.items(): add(K3 + 'SUSUT_RACIK', ix(p=p), '*', v)
for p, v in {KM: .01, KT: .02, PM: .01}.items(): add(K3 + 'REJECT_LINTING', ix(p=p), '*', v)
for p, v in {KM: .005, KT: .01, PM: .005}.items(): add(K3 + 'REJECT_KEMAS', ix(p=p), '*', v)
add(K3 + 'SELISIH_GRAM', '', '*', .01)
add(K3 + 'SUSUT_SIMPAN_DAUN', '', '*', .015)
add(K3 + 'SUSUT_SIMPAN_CENGKEH', '', '*', .005)
for m in M: add(E + 'BASIS_PAKAI', ix(m=m), '*', BASIS_PAKAI[m])       # engine tanpa pengisi lapis 3
add(E + 'STASIUN_PROSES', ix(s=LNT), '*', 'YA')                        # kertas dan filter dipakai di stasiun linting

# ---------------------------------------------------------------- harga dan stok bahan (lapis 3)
bulanan(K3 + 'HARGA_DAUN', '', [70000, 72000, 72000])
add(K3 + 'HARGA_CENGKEH', '', '*', 120000)
add(K3 + 'HARGA_SAUS', '', '*', 250000)
add(K3 + 'HARGA_KERTAS', '', '*', 22)
add(K3 + 'HARGA_KEMASAN', '', '*', 450)
add(K3 + 'HARI_SIMPAN_DAUN', '', '*', 150); add(K3 + 'HARI_MATANG', '', '*', 90)
add(K3 + 'HARI_CENGKEH', '', '*', 60); add(K3 + 'HARI_SAUS', '', '*', 30); add(K3 + 'HARI_KERTAS', '', '*', 30); add(K3 + 'HARI_KEMASAN', '', '*', 20)
for p in P: add(K3 + 'HARI_BDP', ix(p=p), '*', 2)
for p, v in {KM: 10, KT: 12, PM: 20}.items(): add(K3 + 'HARI_JADI', ix(p=p), '*', v)
for p, v in {KM: .001, KT: .002, PM: .004}.items(): add(K3 + 'AFKIR_PCT', ix(p=p), '*', v)

# ---------------------------------------------------------------- kapasitas, jam, upah (lapis 3)
LINI = {RCK: 1, LNT: 3, KMS: 1}
SHIFT = {RCK: 2, LNT: 2, KMS: 2}
HENTI = {RCK: .08, LNT: .1, KMS: .1}
ORANG = {RCK: 4, LNT: 14, KMS: 8}
for s in S:
    add(K3 + 'BASIS_UPAH_ST', ix(s=s), '*', BASIS_UPAH[s])
    add(K3 + 'LINI_ST', ix(s=s), '*', LINI[s]); add(K3 + 'SHIFT_ST', ix(s=s), '*', SHIFT[s]); add(K3 + 'JAM_SHIFT_ST', ix(s=s), '*', 7)
    add(K3 + 'HENTI_ST', ix(s=s), '*', HENTI[s]); add(K3 + 'ORANG_STASIUN', ix(s=s), '*', ORANG[s])
add(K3 + 'KAP_JAM_RACIK', '', '*', 6000)
add(K3 + 'KAP_JAM_KEMAS', '', '*', 3000)
add(K3 + 'BATANG_PER_JAM', '', '*', 60000); add(K3 + 'ISI_PAK_STD', '', '*', 12)
add(E + 'SHIFT_CADANGAN', ix(s=KMS), '*', 1)                           # engine tanpa pengisi lapis 3: shift kemas tambahan
add(E + 'BIAYA_SHIFT_DASAR', ix(s=KMS), '*', 60000000)
add(E + 'HC_HARIAN', '', '*', 72)                                     # pelinting borongan
add(K3 + 'KAP_NORMAL_PABRIK', '', '*', .85)
add(K3 + 'PORSI_BERSAMA_PABRIK', '', '*', 1)
# jam mesin per pak: kretek lintingan tangan tanpa jam mesin di linting
JM = {(KM, RCK): F(1, 6500), (KT, RCK): F(1, 5000), (PM, RCK): F(1, 6500),
      (KM, LNT): F(12, 60000), (PM, LNT): F(16, 60000),
      (KM, KMS): F(1, 3000), (KT, KMS): F(1, 3000), (PM, KMS): F(1, 2700)}
for (p, s), v in JM.items(): add(K3 + 'JAM_MESIN_PAK', ix(p=p, s=s), '*', v)
JO = {(KM, RCK): .0003, (KT, RCK): .0004, (PM, RCK): .0003,
      (KM, LNT): .0008, (KT, LNT): .04, (PM, LNT): .001,
      (KM, KMS): .002, (KT, KMS): .003, (PM, KMS): .002}
for (p, s), v in JO.items(): add(K3 + 'JAM_ORANG_PAK', ix(p=p, s=s), '*', v)
add(K3 + 'TARIF_SATUAN_BORONG', ix(p=KT), '*', 55000)                 # per seribu batang disetor
add(K3 + 'BATANG_PER_SATUAN', ix(p=KT), '*', 1000)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 22000)
EN = {(KM, RCK): .01, (KT, RCK): .01, (PM, RCK): .01, (KM, LNT): .02, (PM, LNT): .025, (KM, KMS): .015, (KT, KMS): .015, (PM, KMS): .018}
for (p, s), v in EN.items(): add(K3 + 'ENERGI_PAK', ix(p=p, s=s), '*', v)
add(K3 + 'HARGA_LISTRIK', '', '*', 1450)

# ---------------------------------------------------------------- overhead pabrik
add(K3 + 'LISTRIK_PABRIK', '', '*', 45000000)
add(K3 + 'PEML_MESIN', '', '*', 40000000)
add(K3 + 'MUTU_PABRIK', '', '*', 35000000)                               # mutu, fumigasi gudang daun, laboratorium
for k, v in {'AIR': 10e6, 'PEML_BANG': 12e6, 'RT_PABRIK': 12e6, 'ASURANSI_PABRIK': 10e6}.items(): add(E + f'POOL_{k}_DASAR', '', '*', int(v))
for k, v in {'LISTRIK': 20000, 'AIR': 3000, 'PEML_MESIN': 15000}.items(): add(E + f'POOL_{k}_TARIF', '', '*', v)
for g, v in {'listrik pabrik': .5, 'air dan utilitas': .4, 'pemeliharaan mesin': .3}.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
for p, v in {KM: 900, KT: 700, PM: 200}.items(): add(E + 'LUAS_PRODUK', ix(p=p), '*', v)   # engine tanpa pengisi lapis 3

# ---------------------------------------------------------------- lapis umum: SDM
SDM = {  # hc, gaji, tunjangan, lembur
 'LANGSUNG': (40, 3900000, 350000, .06), 'TIDAK_LANGSUNG': (18, 4000000, 300000, .04), 'STAF_PABRIK': (10, 8000000, 1200000, None),
 'JUAL': (14, 6000000, 1500000, None), 'UMUM': (12, 9000000, 2000000, None)}
for k, (hc, gp, tj, lb) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
    if lb: add('L1.9.LEMBUR_PCT', ix(k=k), '*', lb)
    add('L1.9.FAKTOR_THR', ix(k=k), '*', 1); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', 1)
for i, v in [('BULAN_THR', 3), ('BULAN_BONUS', 12), ('TARIF_KES', .04), ('BATAS_KES', 12000000), ('TARIF_JHT', .037), ('TARIF_JKK', .0054), ('TARIF_JKM', .003),
             ('TARIF_JP', .02), ('BATAS_JP', 10000000), ('HARI_BAYAR_GAJI', 5), ('HARI_BAYAR_BPJS', 10)]:
    add('L1.9.' + i, '', '*', v)
add('L1.12.HARI_AKRUAL', '', '*', 5)
add('L1.9.IMBALAN_KERJA', '', '*', 10000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 12000000)

# ---------------------------------------------------------------- lapis umum: beban jual dan umum
add('L1.10.SEWA_KANTOR_DASAR', ix(d=DEPT), '*', 10000000)
add('L1.10.PROFESIONAL_DASAR', ix(d=DEPT), '*', 25000000)
add('L1.10.ATK_DASAR', ix(d=DEPT), '*', 3000000)
for c, v in {DST: 120, GRS: 200}.items(): add('L1.8.KIRIM_UNIT', ix(c=c), '*', v)
add('L1.8.KOMISI_PCT', ix(c=GRS), '*', .005)
add('L1.8.PROMOSI_DASAR', '', '*', 90000000)
add('L1.8.LISTING', ix(c=GRS), '*', 15000000)

# ---------------------------------------------------------------- lapis umum: modal kerja dan pajak
for c, (dso, ck) in {DST: (21, .005), GRS: (14, .01)}.items():
    add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1); add('L1.14.CKPN_PCT', ix(c=c), '*', ck)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 20)
bulanan('L1.14.UM_PEMASOK', '', [300000000, 300000000, 450000000])     # uang muka pembelian daun ke pemasok
add('L1.13.TARIF_PPN', '', '*', .11); add('L1.13.PORSI_PPN_MASUKAN', '', '*', .9); add('L1.13.TARIF_PPH', '', '*', .22)
for t in T:
    add('L1.13.KOREKSI', '', t, 5000000); add('L1.13.PPH25', '', t, 60000000); add('L1.15.PDPT_BUNGA', '', t, 800000)
add('L1.15.LAIN_LAIN', '', '2027-02', 3000000)
add('L1.13.DIVIDEN', '', '2027-03', 600000000)

# ---------------------------------------------------------------- lapis umum: aset tetap, sewa, pendanaan
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tuj); add('L1.11.UMUR', ix(a=a), '*', umur)
    if sisa: add('L1.11.NILAI_SISA', ix(a=a), '*', sisa)
    if tgl: add('L1.11.TGL', ix(a=a), '*', tgl); add('L1.11.HARGA_AWAL', ix(a=a), '*', harga); add('L1.11.AKUM_AWAL', ix(a=a), '*', akum)
add('L1.11.CAPEX', ix(a='mesin kemas tambahan'), '2027-02', 500000000)
add('L1.11.BULAN_SIAP', ix(a='mesin kemas tambahan'), '*', '2027-03')
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-01')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 36); add('L1.12.DISKONTO', ix(l=SEWA), '*', .12)
for t in T: add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 20000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 48000000); add('L1.12.MASA_MANFAAT', '', '*', 12)
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
add('L1.12.BUNGA_PCT', ix(f='kredit investasi'), '*', .11); add('L1.12.BUNGA_PCT', ix(f='rekening koran'), '*', .135)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-02', 400000000)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 60000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 5000000000)
add('L1.12.KAS_MIN', '', '*', 1000000000)
W('isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal 31 Des 2026 dan neraca saldo pembuka
SA = []
def sa(i, idx, v): SA.append([i, idx, num(v)])
KAS = 2500000000
sa('L1.15.KAS', '', KAS)
PIUT = {DST: 5200000000, GRS: 1500000000}
CK = {DST: .005, GRS: .01}
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUT[c]); sa('L1.14.CKPN_SALDO', ix(c=c), PIUT[c] * CK[c])
STOK_M = {DAUN: (52000, 68000), CGK: (3400, 118000), SAUS: (60, 250000), KRT: (3100000, 22), KEM: (450000, 450)}
for m, (q, h) in STOK_M.items(): sa(E + 'STOK_UNIT', ix(m=m), q); sa(E + 'SALDO_BAHAN', ix(m=m), q * h)
# barang jadi: unit, biaya per unit tanpa cukai, saldo WIP; cukai melekat per unit; stok pita unit dan nilai per pita
JADI = {KM: (130000, 1450, 70000000), KT: (85000, 2550, 45000000), PM: (40000, 1550, 12000000)}
CUKAI_U = {KM: 9532, KT: 3317, PM: 10733}                            # cukai melekat per pak (PM: 80% bermode pita)
PITA_U = {KM: 9504, KT: 3300, PM: 13376}                             # nilai per keping pita
PITA_Q = {KM: 280000, KT: 150000, PM: 50000}
for p, (q, h, w) in JADI.items():
    sa(E + 'SALDO_WIP', ix(p=p), w); sa(E + 'STOK_JADI_UNIT', ix(p=p), q); sa(E + 'SALDO_JADI', ix(p=p), q * h)
    sa(E + 'CUKAI_JADI_SALDO', ix(p=p), q * CUKAI_U[p]); sa(E + 'PITA_STOK_UNIT', ix(p=p), PITA_Q[p]); sa(E + 'PITA_SALDO', ix(p=p), PITA_Q[p] * PITA_U[p])
UCK = {KM: 5400000000, KT: 700000000, PM: 1450000000}                  # utang cukai ditunda; pajak rokok 10% dari itu
for p in P: sa(E + 'UTANG_CUKAI', ix(p=p), UCK[p]); sa(E + 'UTANG_PAJAK_ROKOK', ix(p=p), UCK[p] // 10)
NRV0 = 2000000
sa(E + 'CAD_NRV', ix(p=PM), NRV0)
for a, (tuj, umur, tgl, harga, akum, sisa) in AS.items():
    sa('L1.11.HARGA', ix(a=a), harga); sa('L1.11.AKUM', ix(a=a), akum); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 3000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
UMP = 300000000
sa('L1.12.PREPAID_SALDO', '', 20000000); sa('L1.12.AKRUAL', '', 30000000); sa('L1.12.PROVISI', '', 0); sa('L1.14.UM_PEMASOK', '', UMP)
UB, UL = 1100000000, 500000000
sa('L1.14.UTANG_BAHAN', '', UB); sa('L1.14.UTANG_LAIN', '', UL)
UT = {}
for k, (hc, gp, tj, lb) in SDM.items():
    bln = hc * (gp + tj)
    g_, b_, t_ = round(bln * 5 / 31, -5), round(bln * .1, -5), round(bln * 9 / 12, -5)
    sa('L1.9.UTANG_GAJI', ix(k=k), g_); sa('L1.9.UTANG_BPJS', ix(k=k), b_); sa('L1.9.UTANG_THR', ix(k=k), t_); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
    UT[k] = (g_, b_, t_)
LIMB, PPN = 420000000, 650000000
sa('L1.9.LIAB_IMBALAN', '', LIMB); sa('L1.13.SALDO_PPN', '', PPN); sa('L1.13.UTANG_PPH', '', 0); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0)
MODAL = 8000000000
sa('L1.13.MODAL', '', MODAL); sa('L1.13.AKUM_OCI', '', 0)
d = dict(KAS=KAS, PIUTANG=sum(PIUT.values()), CKPN=-sum(PIUT[c] * CK[c] for c in C), UM_BELI=UMP, PREPAID=20000000,
         PERS_BAHAN=sum(q * h for q, h in STOK_M.values()), PERS_WIP=sum(w for _, _, w in JADI.values()),
         PERS_JADI=sum(q * h + q * CUKAI_U[p] for p, (q, h, _) in JADI.items()), K18_PERS_PITA=sum(PITA_Q[p] * PITA_U[p] for p in P), PENYISIHAN_PERS=-NRV0,
         ASET_TETAP=sum(v[3] for v in AS.values()), AKUM=-sum(v[4] for v in AS.values()), UTANG_USAHA=-UB, UTANG_LAIN=-UL, AKRUAL=-30000000,
         UTANG_THR=-sum(v[2] for v in UT.values()), UTANG_GAJI=-sum(v[0] for v in UT.values()), UTANG_BPJS=-sum(v[1] for v in UT.values()),
         K18_UTANG_CUKAI=-sum(UCK.values()), K18_UTANG_PAJAK_ROKOK=-sum(v // 10 for v in UCK.values()),
         LIAB_IMBALAN=-LIMB, UTANG_PPN=-PPN, UTANG_BANK=-3000000000, MODAL=-MODAL)
d = {k: F(str(v)) if isinstance(v, float) else F(v) for k, v in d.items()}
d['SALDO_LABA'] = -sum(d.values())                          # saldo laba sebagai penyeimbang neraca pembuka
sa('L1.13.SALDO_LABA', '', -d['SALDO_LABA'])
W('saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W('tb_awal.csv', ['akun', 'nilai'], [[k, num(v)] for k, v in d.items()])
assert sum(d.values()) == 0
print('isian', len(IS), 'saldo awal', len(SA), 'saldo laba awal', num(-d['SALDO_LABA']))
