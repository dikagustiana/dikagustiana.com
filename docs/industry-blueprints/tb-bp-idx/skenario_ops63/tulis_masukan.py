"""Menulis masukan REKAAN OPS-63 (perusahaan jasa TI rekaan, DUA ENGINE), tiga bulan BP Jan-Mar 2027.
  engine E8 (jam tertagih): konsultan senior, menengah, junior menjual jam konsultasi dan implementasi (T&M) dan menjual kembali
           perangkat keras dan lisensi pihak ketiga (prinsipal sebagian, agen sebagian); aset pengembangan alat kerja internal.
  engine E7 (proyek): satu proyek implementasi sistem harga tetap per milestone (ditandatangani Oktober 2026) dan satu kontrak
           layanan terkelola berlangganan 20 bulan (ditandatangani Januari 2027, uang muka langganan diterima di muka).
Aliran antar-engine:
  (1) penjualan internal: sebagian jam T&M konsultan (PORSI_INTERNAL_E8, kanal jam orang) dipakai proyek harga tetap sebagai
      subkontrak item pembangunan dan integrasi (PORSI_SUBKON_E7). Penjualan itu dieliminasi dari pendapatan, beban pokok, piutang,
      PPN, dan utang (L2.IF.PDPT_INTERNAL). Registry tidak punya baris yang menghubungkan penjualan internal E8 dengan biaya subkon E7;
      HARGA_SUBKON_E7 per bulan diisi = penjualan internal E8 hasil mesin / (volume terpasang x porsi subkon), dibaca dari keluaran
      putaran sebelumnya (pola PRD-47). Dicatat sebagai celah di CATATAN-PAKET.md, bukan angka penutup diam-diam.
  (2) biaya bersama lapis umum (SDM langsung, tidak langsung, staf, penyusutan) dibagi 65% jam tertagih / 35% proyek.
  (3) kanal bersama: empat kanal sama di kedua engine dan lapis umum (piutang, CKPN, PPN, komisi per kanal).
Anggota ditulis PER LINGKUP (E7, E8, L1). Isian ditulis pada lapis paling khusus. Tanpa nama perusahaan, orang, merek, atau kota.
Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py   (dua kali: putaran kedua membaca keluaran mesin)
"""
import csv, os, re, sys
from decimal import Decimal as D
from fractions import Fraction as F

B = '/home/claude/backtest'
OUT = B + '/OPS-63'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K, E7, E8 = 'L3.OPS63.', 'L2.E7.', 'L2.E8.'

# ------------------------------------------------------------------ anggota
TM, HWL, PRY, LYN = C = ['jam orang (T&M)', 'perangkat dan lisensi pihak ketiga', 'proyek harga tetap dan milestone', 'layanan terkelola berlangganan']
SEN, MEN, JUN = R8 = ['konsultan senior', 'konsultan menengah', 'konsultan junior']
JAM, HW, LIS = P8 = ['jam konsultasi dan implementasi', 'perangkat keras pihak ketiga', 'lisensi pihak ketiga']
MHW, MLIS = M8 = ['perangkat keras untuk dijual kembali', 'lisensi untuk dijual kembali']
S8 = ['lingkungan pengembangan dan uji internal']
G8 = ['upah tidak langsung', 'gaji staf penyelia', 'penyusutan peralatan layanan', 'pemeliharaan perangkat', 'kendaraan operasional',
      'lisensi perangkat lunak alat kerja', 'utilitas operasi', 'asuransi tanggung gugat profesi', 'pelatihan dan sertifikasi',
      'pemeliharaan fasilitas operasi']                                                            # urutan SUSUN_g E8
PROY, LAYN = R7 = ['proyek harga tetap per milestone', 'layanan terkelola berlangganan']
ANL, BGN, OPS = I7 = ['analisis dan desain', 'pembangunan dan integrasi', 'operasi dan dukungan']
CLD = 'lisensi dan layanan cloud proyek'; M7 = [CLD]
ENV = 'lingkungan pengembangan dan uji proyek'; S7 = [ENV]
G7 = ['sdm tidak langsung proyek', 'staf manajemen proyek', 'penyusutan perangkat proyek', 'ruang tim proyek', 'utilitas dan cloud dasar',
      'pemeliharaan perangkat proyek', 'keamanan informasi', 'asuransi proyek', 'pengamanan akses data', 'uji mutu dan pengujian']   # urutan SUSUN_g E7
BASIS7 = {ANL: 'BULANAN', BGN: 'BULANAN', OPS: 'BULANAN'}      # semua item dikerjakan konsultan bergaji bulanan
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'server dan perangkat jaringan': ('PABRIK', 60, None, '2024-01', 3600000000, 2160000000),
    'laptop konsultan': ('PABRIK', 36, None, '2025-07', 2400000000, 1200000000),
    'perangkat lab pengujian baru': ('PABRIK', 48, None, None, None, None),
    'kendaraan pemasaran': ('JUAL', 96, 80000000, '2023-01', 400000000, 160000000),
    'peralatan kantor': ('UMUM', 48, None, '2024-07', 300000000, 112500000)}
SEWA = 'ruang kantor proyek'


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    if isinstance(v, D): return format(v, 'f')
    v = F(v) if not isinstance(v, F) else v
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['c', 'L1', c, ''] for c in C]
ang += [['r', 'E8', x, ''] for x in R8] + [['p', 'E8', x, ''] for x in P8] + [['c', 'E8', x, ''] for x in C]
ang += [['m', 'E8', x, ''] for x in M8] + [['s', 'E8', x, ''] for x in S8] + [['g', 'E8', x, ''] for x in G8]
ang += [['r', 'E7', x, ''] for x in R7] + [['i', 'E7', x, f'L2.E7.BASIS_UPAH={BASIS7[x]}'] for x in I7] + [['c', 'E7', x, ''] for x in C]
ang += [['m', 'E7', x, ''] for x in M7] + [['s', 'E7', x, ''] for x in S7] + [['g', 'E7', x, ''] for x in G7]
ang += [['k', 'L1', k, ''] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM')] + [['u', 'L1', u, ''] for u in ('PABRIK', 'JUAL', 'UMUM')]
ang += [['d', 'L1', d, ''] for d in ('keuangan', 'SDM dan umum')]
ang += [['a', 'L1', a, f'L1.11.TUJUAN={v[0]}'] for a, v in ASET.items()]
ang += [['l', 'L1', SEWA, 'L1.12.TUJUAN_SEWA=PABRIK'], ['f', 'L1', 'kredit investasi', 'L1.12.JENIS=BERJANGKA'], ['f', 'L1', 'rekening koran', 'L1.12.JENIS=REVOLVER']]
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

IS = []
def add(i, x, per, v): IS.append([i, x, per, v if isinstance(v, str) else num(v)])
def addt(i, x, vs):                              # isian per bulan; sama semua bulan -> '*'; nol dilewati
    if not isinstance(vs, (list, tuple)): vs = [vs] * len(T)
    if len(set(vs)) == 1: add(i, x, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v != 0: add(i, x, t, v)

# ================================================================== lapis umum
add('L1.1.STATUS', '', '*', 'BP')
addt('L1.1.HARI_LIBUR', '', [11, 9, 9])                    # akhir pekan dan libur nasional: hari kerja 20 / 19 / 22
addt('L1.1.INFLASI', '', [F(3, 1000), F(4, 1000), F(3, 1000)])
add('L1.1.NAIK_UPAH', '', '2027-01', F(7, 100))
add('L1.9.TARIF_JAM_HARIAN', '', '*', 120000)              # konsultan lepas dibayar per jam
SDM = {'LANGSUNG': (130, 13500000, 2500000, .05), 'TIDAK_LANGSUNG': (14, 7000000, 1000000, .05), 'STAF_PABRIK': (12, 22000000, 3000000, 0),
       'JUAL': (8, 12000000, 2000000, 0), 'UMUM': (16, 14000000, 2500000, 0)}
for k, (hc, gp, tj, lb) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
    if lb: add('L1.9.LEMBUR_PCT', ix(k=k), '*', lb)
    add('L1.9.FAKTOR_THR', ix(k=k), '*', 1); add('L1.9.FAKTOR_BONUS', ix(k=k), '*', .5)
for i, v in (('BULAN_THR', 3), ('BULAN_BONUS', 2), ('TARIF_KES', .04), ('BATAS_KES', 12000000), ('TARIF_JHT', .037), ('TARIF_JKK', .0024), ('TARIF_JKM', .003),
             ('TARIF_JP', .02), ('BATAS_JP', 10000000), ('HARI_BAYAR_GAJI', 5), ('HARI_BAYAR_BPJS', 10)):
    add('L1.9.' + i, '', '*', v)
add('L1.12.HARI_AKRUAL', '', '*', 5)
addt('L1.9.IMBALAN_KERJA', '', 25000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 40000000); add('L1.9.UKUR_ULANG', '', '2027-03', 15000000)
for g, d, v in (('SEWA_KANTOR', 'keuangan', 60000000), ('UTIL_KANTOR', 'SDM dan umum', 15000000), ('KOMUNIKASI', 'SDM dan umum', 20000000),
                ('ATK', 'SDM dan umum', 5000000), ('PROFESIONAL', 'keuangan', 35000000), ('TI', 'keuangan', 25000000), ('TI', 'SDM dan umum', 10000000),
                ('BANK', 'keuangan', 3000000)):
    add(f'L1.10.{g}_DASAR', ix(d=d), '*', v)
addt('L1.18.BIAYA_BERSAMA', '', 20000000); add('L1.18.PORSI_ENTITAS', '', '*', .25)
add('L1.8.PROMOSI_DASAR', '', '*', 40000000)
addt('L1.8.LISTING', ix(c=HWL), 4000000)                   # daftar mitra di portal penjual kembali
add('L1.8.KIRIM_UNIT', ix(c=HWL), '*', 75000)              # pengiriman dan aktivasi per unit perangkat dan lisensi
add('L1.8.KOMISI_PCT', ix(c=HWL), '*', .02); add('L1.8.KOMISI_PCT', ix(c=TM), '*', .01)
for c, ck, dso in ((TM, .01, 40), (HWL, .015, 30), (PRY, .005, 45), (LYN, .005, 30)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 20)
addt('L1.14.UM_PEMASOK', '', [20000000, 20000000, 15000000])
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='perangkat lab pengujian baru'), '2027-01', 400000000); add('L1.11.CAPEX', ix(a='perangkat lab pengujian baru'), '2027-02', 200000000)
add('L1.11.BULAN_SIAP', ix(a='perangkat lab pengujian baru'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan pemasaran'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan pemasaran'), '2027-03', 260000000)
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK'); add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02')
add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 24); add('L1.12.DISKONTO', ix(l=SEWA), '*', .11)
for t in T[1:]: add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 45000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 120000000); add('L1.12.MASA_MANFAAT', '', '*', 12); add('L1.12.SISA_MASA_AWAL', '', '*', 3)
addt('L1.12.PROVISI_BEBAN', '', [5000000, 5000000, 8000000]); add('L1.12.PROVISI_PAKAI', '', '2027-02', 6000000)   # klaim garansi jasa umum
add('L1.12.JENIS', ix(f='kredit investasi'), '*', 'BERJANGKA'); add('L1.12.JENIS', ix(f='rekening koran'), '*', 'REVOLVER')
add('L1.12.BUNGA_PCT', ix(f='kredit investasi'), '*', .1); add('L1.12.BUNGA_PCT', ix(f='rekening koran'), '*', .12)
addt('L1.12.ANGSURAN', ix(f='kredit investasi'), 100000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 3000000000); add('L1.12.KAS_MIN', '', '*', 2000000000)
add('L1.13.TARIF_PPN', '', '*', .11); add('L1.13.PORSI_PPN_MASUKAN', '', '*', .9); add('L1.13.TARIF_PPH', '', '*', .22)
addt('L1.13.KOREKSI', '', 10000000); addt('L1.13.PPH25', '', 230000000); addt('L1.15.PDPT_BUNGA', '', 3000000)
addt('L1.13.PAJAK_TANGGUHAN_SALDO', '', [40000000, 42000000, 45000000])
add('L1.13.BAYAR_PPH29', '', '2027-03', 150000000); add('L1.15.LAIN_LAIN', '', '2027-02', 5000000)
add('L1.13.DIVIDEN', '', '2027-03', 1000000000)

# ================================================================== lapis khusus dan engine E8 (jam tertagih)
add(K + 'PORSI_BERSAMA_E8', '', '*', .65); add(K + 'PORSI_BERSAMA_E7', '', '*', .35)
for r_, po, hh, js, ab, lb in ((SEN, .13, 0, 8, 1.5, 40), (MEN, .22, 0, 8, 1, 80), (JUN, .30, 3, 8, 1, 120)):   # 65% orang langsung di jam tertagih
    add(K + 'PORSI_PERAN_E8', ix(r=r_), '*', po); add(K + 'JAM_HARI_E8', ix(r=r_), '*', js)
    add(K + 'HARI_ABSEN_E8', ix(r=r_), '*', ab); add(K + 'JAM_LEMBUR_E8', ix(r=r_), '*', lb)
    if hh: add(K + 'HC_HARIAN_E8', ix(r=r_), '*', hh)
S_ = S8[0]
add(K + 'UNIT_ALAT_E8', ix(s=S_), '*', 4); add(K + 'JAM_OPERASI_ALAT_E8', ix(s=S_), '*', 22); add(K + 'HENTI_ALAT_E8', ix(s=S_), '*', .05)
add(K + 'JAM_ALAT_UNIT_E8', ix(p=JAM, s=S_), '*', .15); add(K + 'JAM_ALAT_UNIT_E8', ix(p=HW, s=S_), '*', 2)
for (p, r_), v in {(JAM, SEN): .2, (JAM, MEN): .35, (JAM, JUN): .45, (HW, MEN): 1, (HW, JUN): 3, (LIS, JUN): .5}.items():
    add(K + 'JAM_UNIT_E8', ix(p=p, r=r_), '*', v)
add(K + 'ULANG_PCT_E8', ix(p=JAM), '*', .03); add(K + 'ULANG_PCT_E8', ix(p=HW), '*', .02)
add(K + 'QC_PCT_E8', ix(p=JAM), '*', .04); add(K + 'TUNGGU_PCT_E8', ix(p=JAM), '*', .05)
addt(K + 'PERMINTAAN_E8', ix(p=JAM, c=TM), [9800, 7000, 10600])
addt(K + 'PERMINTAAN_E8', ix(p=HW, c=HWL), [20, 12, 26])
addt(K + 'PERMINTAAN_E8', ix(p=LIS, c=HWL), [300, 220, 380])
addt(K + 'TOLAK_UNIT_E8', ix(p=JAM, c=TM), [0, 0, 200])     # Maret: konsultan menengah penuh, sebagian permintaan ditolak
addt(K + 'VOL_TAK_TAGIH_E8', ix(p=JAM, c=TM), [150, 120, 180])
add(K + 'TARIF_JAM_E8', '', '*', 420000)
add(K + 'DISKON_E8', ix(p=JAM, c=TM), '*', .05); add(K + 'DISKON_E8', ix(p=HW, c=HWL), '*', .02)
add(K + 'SLA_E8', ix(p=JAM, c=TM), '*', .01)
add(K + 'HARI_WIP_E8', ix(c=TM), '*', 12); add(K + 'HARI_WIP_E8', ix(c=HWL), '*', 3)
add(K + 'UM_KLIEN_E8', ix(c=TM), '2027-01', 600000000); add(K + 'UM_KLIEN_E8', ix(c=TM), '2027-03', 400000000)
add(K + 'DINAS_UNIT_E8', ix(p=JAM), '*', .01); add(K + 'TARIF_DINAS_E8', ix(p=JAM), '*', 1500000)
add(K + 'DINAS_UNIT_E8', ix(p=HW), '*', .2); add(K + 'TARIF_DINAS_E8', ix(p=HW), '*', 1200000)
add(K + 'TAGIH_DINAS_E8', ix(p=JAM), '*', .7)
add(K + 'HARI_UM_DINAS_E8', '', '*', 5)
add(K + 'SUBKON_UNIT_E8', ix(p=HW), '*', 1500000)       # mitra pemasang perangkat
add(K + 'HARGA_JUAL_HW', '', '*', 80000000); addt(K + 'HARGA_BELI_HW', '', [68000000, 68000000, 69500000]); add(K + 'PRINSIPAL_HW', '', '*', .8)
add(K + 'HARGA_JUAL_LIS', '', '*', 4000000); add(K + 'HARGA_BELI_LIS', '', '*', 3400000); add(K + 'PRINSIPAL_LIS', '', '*', .25)
add(K + 'SELISIH_PAKAI_E8', ix(m=MHW), '*', .01)
add(K + 'DIO_BAHAN_E8', ix(m=MHW), '*', 15); add(K + 'DIO_BAHAN_E8', ix(m=MLIS), '*', 5)
for i, v in (('PEML_ALAT_E8', 25000000), ('KENDARAAN_E8', 12000000), ('LISENSI_E8', 60000000), ('UTIL_E8', 30000000), ('ASURANSI_E8', 15000000),
             ('PELATIHAN_E8', 45000000), ('FASILITAS_E8', 20000000)):
    add(K + i, '', '*', v)
add(K + 'KAP_NORMAL_E8', '', '*', .75)
add(K + 'PORSI_INTERNAL_E8', ix(c=TM), '*', .1)          # 10% jam T&M dipakai proyek harga tetap (subkon internal)
add(K + 'PORSI_KAPITAL_E8', '', '*', .15); add(K + 'MASA_AMORT_E8', '', '*', 36)
# engine E8 tanpa pengisi lapis khusus
addt(E8 + 'BEBAN_JUAL_LAIN', ix(c=HWL), 5000000)         # sertifikasi mitra penjual kembali
add(E8 + 'BIAYA_LAIN', ix(p=JAM), '2027-02', 20000000)   # audit keamanan pekerjaan klien
for p, l in ((JAM, 600), (HW, 80), (LIS, 20)): add(E8 + 'LUAS_JASA', ix(p=p), '*', l)
add(E8 + 'POOL_PEML_ALAT_TARIF', '', '*', 5000); add(E8 + 'POOL_KENDARAAN_TARIF', '', '*', 1000)
addt(E8 + 'POOL_UTIL_OPS_TARIF', '', [3000, 3000, 3200])
for g, v in {'upah tidak langsung': .2, 'pemeliharaan perangkat': .4, 'kendaraan operasional': .5, 'utilitas operasi': .5}.items():
    add(E8 + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ================================================================== lapis khusus dan engine E7 (proyek)
add(K + 'PEMILIK_PROYEK', '', '*', PRY); add(K + 'PEMILIK_LAYANAN', '', '*', LYN)
add(K + 'BULAN_TTD_E7', ix(r=PROY), '*', '2026-10'); add(K + 'BULAN_SERAH_E7', ix(r=PROY), '*', '2027-09')
add(K + 'BULAN_TTD_E7', ix(r=LAYN), '*', '2027-01'); add(K + 'BULAN_SERAH_E7', ix(r=LAYN), '*', '2028-08')
NILAI = {PROY: 14000000000, LAYN: 7000000000}               # layanan: 350 jt x 20 bulan
VOL = {(PROY, ANL): 1000, (PROY, BGN): 3600, (PROY, OPS): 300, (LAYN, ANL): 80, (LAYN, OPS): 1200}   # hari orang
KOEF = {(BGN, CLD): .1, (OPS, CLD): .5}                       # lisensi pengguna atau paket cloud per hari orang
HARGA_RAP = 1500000
UPAH_RAP = {(PROY, ANL): 1500000, (PROY, BGN): 2070000, (PROY, OPS): 1500000, (LAYN, ANL): 1500000, (LAYN, OPS): 1500000}   # pembangunan: 30% subkon internal
ALAT_RAP = {x: 100000 for x in VOL}
OVH_RAP = {PROY: 1000000000, LAYN: 800000000}
KURVA = {(PROY, ANL): [.2, .2, .15], (PROY, BGN): [.11, .07, .13], (PROY, OPS): [0, 0, .05], (LAYN, ANL): [.6, .4, 0], (LAYN, OPS): [.05, .05, .05]}
KURVA0 = {(PROY, ANL): .45, (PROY, BGN): .05}
VO = {(PROY, BGN, '2027-03'): 60}; HARGA_VO = {(PROY, BGN): 4000000}; VO_SAH = {(PROY, '2027-03'): .8}
SUBKON = {(PROY, BGN): [.3, .35, .25]}                          # porsi pembangunan dikerjakan konsultan jam tertagih (subkon internal)
OVERRUN = {PROY: .03}
TERMIN = {PROY: [0, .15, .1], LAYN: [.05, .05, .05]}
UM = {PROY: .1, LAYN: .15}
RETENSI = {PROY: .05}
GARANSI = {PROY: .01}
PERBAIKAN = {(PROY, '2027-03'): 15000000}
for r_ in R7:
    add(K + 'HARGA_KONTRAK_E7', ix(r=r_), '*', NILAI[r_]); add(K + 'OVH_ANGGARAN_E7', ix(r=r_), '*', OVH_RAP[r_])
    addt(K + 'TERMIN_E7', ix(r=r_), TERMIN[r_]); add(K + 'UM_E7', ix(r=r_), '*', UM[r_])
    if r_ in RETENSI: add(K + 'RETENSI_E7', ix(r=r_), '*', RETENSI[r_])
    if r_ in GARANSI: add(K + 'GARANSI_E7', ix(r=r_), '*', GARANSI[r_])
    if r_ in OVERRUN: add(K + 'OVERRUN_E7', ix(r=r_), '*', OVERRUN[r_])
for (r_, t), v in PERBAIKAN.items(): add(K + 'BIAYA_PERBAIKAN_E7', ix(r=r_), t, v)
for (r_, i), v in VOL.items():
    add(K + 'VOL_ITEM_E7', ix(r=r_, i=i), '*', v); add(K + 'UPAH_ANGGARAN_E7', ix(r=r_, i=i), '*', UPAH_RAP[(r_, i)])
    add(K + 'ALAT_ANGGARAN_E7', ix(r=r_, i=i), '*', ALAT_RAP[(r_, i)])
for (r_, i), vs in KURVA.items(): addt(K + 'KURVA_E7', ix(r=r_, i=i), vs)
for (i, m), v in KOEF.items(): add(K + 'KOEF_E7', ix(i=i, m=m), '*', v)
add(K + 'HARGA_ANGGARAN_E7', ix(m=CLD), '*', HARGA_RAP)
addt(K + 'HARGA_LOKAL_E7', ix(m=CLD), [1550000, 1550000, 1580000])
add(K + 'SELISIH_PAKAI_E7', ix(m=CLD), '*', .02); add(K + 'DIO_E7', ix(m=CLD), '*', 10); add(K + 'USANG_E7', ix(m=CLD), '*', .01)
for (r_, i), vs in SUBKON.items(): addt(K + 'PORSI_SUBKON_E7', ix(r=r_, i=i), vs)
add(K + 'UNIT_SD_E7', ix(s=ENV), '*', 6); add(K + 'SHIFT_E7', ix(s=ENV), '*', 1); add(K + 'JAM_SHIFT_E7', ix(s=ENV), '*', 24); add(K + 'HENTI_E7', ix(s=ENV), '*', .05)
for i, v in ((ANL, 1), (BGN, 6), (OPS, 4)): add(K + 'JAM_SD_E7', ix(i=i, s=ENV), '*', v)
add(K + 'JAM_HARI_E7', '', '*', 8)
for i in I7: add(K + 'JAM_ORANG_E7', ix(i=i), '*', 8)
for i, v in (('KANTOR_E7', 40000000), ('UTIL_E7', 25000000), ('PEML_E7', 15000000), ('KESELAMATAN_E7', 20000000), ('ASURANSI_E7', 8000000),
             ('PENGAMANAN_E7', 10000000), ('UJI_MUTU_E7', 12000000)):
    add(K + i, '', '*', v)
add(K + 'KAP_NORMAL_E7', '', '*', .85)
# engine E7 tanpa pengisi lapis khusus
for i in I7: add(E7 + 'BASIS_UPAH', ix(i=i), '*', BASIS7[i])
for (r_, i, t), v in VO.items(): add(E7 + 'VOL_VO', ix(r=r_, i=i), t, v)
for (r_, i), v in HARGA_VO.items(): add(E7 + 'HARGA_VO', ix(r=r_, i=i), '*', v)
for (r_, t), v in VO_SAH.items(): add(E7 + 'VO_SAH_PCT', ix(r=r_), t, v)
add(E7 + 'MOBIL_DEMOB', ix(r=LAYN), '2027-01', 45000000)     # transisi dan orientasi layanan terkelola
add(E7 + 'OVH_TUNDA', ix(r=PROY), '2027-03', 30000000)       # perpanjangan tim karena keterlambatan data klien
TENDER = {PRY: dict(DITAWAR=[0, 18e9, 0], DILEWATI=[6e9, 0, 0], WIN=.3, TELAAH=.0005, AWAL=.004),
          LYN: dict(DITAWAR=[5e9, 0, 8e9], DILEWATI=[0, 3e9, 0], WIN=.4, TELAAH=.0003, AWAL=.003)}
for c, d in TENDER.items():
    addt(E7 + 'NILAI_DITAWAR', ix(c=c), [int(v) for v in d['DITAWAR']]); addt(E7 + 'NILAI_DILEWATI', ix(c=c), [int(v) for v in d['DILEWATI']])
    add(E7 + 'WIN_RATE', ix(c=c), '*', d['WIN']); add(E7 + 'TARIF_TELAAH', ix(c=c), '*', d['TELAAH']); add(E7 + 'TARIF_AWAL', ix(c=c), '*', d['AWAL'])
addt(E7 + 'PORSI_SEWA', ix(s=ENV), [.15, .15, .25]); add(E7 + 'TARIF_SEWA', ix(s=ENV), '*', 60000)   # kapasitas cloud sewaan saat puncak
add(E7 + 'POOL_UTIL_LAP_TARIF', '', '*', 8000); add(E7 + 'POOL_PEML_ALAT_TARIF', '', '*', 3000)
addt(E7 + 'POOL_UJI_MUTU_TARIF', '', [F(2, 1000), F(2, 1000), F(25, 10000)])
for g, v in {'sdm tidak langsung proyek': .2, 'utilitas dan cloud dasar': .5, 'pemeliharaan perangkat proyek': .4, 'uji mutu dan pengujian': .5}.items():
    add(E7 + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E7 + 'LUAS_LOKASI', ix(r=PROY), '*', 300); add(E7 + 'LUAS_LOKASI', ix(r=LAYN), '*', 120)

# ---------- aliran (1): harga subkon internal = penjualan internal E8 / (volume terpasang x porsi subkon)
def vol_terpasang(r_, i, t):
    k_ = T.index(t)
    return F(VOL[(r_, i)]) * F(str(KURVA[(r_, i)][k_])) + VO.get((r_, i, t), 0)
INTERNAL = {t: None for t in T}
_hasil = OUT + '/keluaran/hasil.csv'
if os.path.exists(_hasil) and '--awal' not in sys.argv:
    for r in csv.DictReader(open(_hasil, encoding='utf-8')):
        if r['id'] == E8 + 'IF_PDPT_INTERNAL' and r['nilai'] not in ('', 'GALAT'): INTERNAL[r['periode']] = D(r['nilai'])
HARGA_SUBKON = []
for k_, t in enumerate(T):
    q = vol_terpasang(PROY, BGN, t) * F(str(SUBKON[(PROY, BGN)][k_]))
    if INTERNAL[t] is None: HARGA_SUBKON.append(D(3400000))
    else: HARGA_SUBKON.append((INTERNAL[t] / (D(q.numerator) / D(q.denominator))).quantize(D('0.000001')))
for t, v in zip(T, HARGA_SUBKON): add(K + 'HARGA_SUBKON_E7', ix(r=PROY, i=BGN), t, v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ================================================================== saldo_awal dan tb_awal
SA = []
def sa(i, x, v): SA.append([i, x, num(v)])
PIUTANG0 = {TM: 3600000000, HWL: 1500000000, PRY: 1400000000, LYN: 0}
CKPN0 = {c: F(PIUTANG0[c]) * F(str(dict(((TM, .01), (HWL, .015), (PRY, .005), (LYN, .005)))[c])) for c in C}
sa('L1.15.KAS', '', 7000000000)
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUTANG0[c]); sa('L1.14.CKPN_SALDO', ix(c=c), CKPN0[c]); sa('L1.14.UM_PELANGGAN', ix(c=c), 0)
# E8
ABT0 = {TM: 1300000000, HWL: 50000000, PRY: 0, LYN: 0}; MUKA0 = {TM: 300000000, HWL: 0, PRY: 0, LYN: 0}
for c in C: sa(E8 + 'ASET_BELUM_TAGIH', ix(c=c), ABT0[c]); sa(E8 + 'PDPT_MUKA', ix(c=c), MUKA0[c])
STOK8 = {MHW: (4, 68000000), MLIS: (20, 3400000)}
for m, (q, h) in STOK8.items(): sa(E8 + 'STOK_UNIT', ix(m=m), q); sa(E8 + 'SALDO_BAHAN', ix(m=m), q * h)
sa(E8 + 'UM_DINAS', '', 25000000); sa(E8 + 'SALDO_PENGEMBANGAN', '', 400000000)
# E7: proyek berjalan sejak Oktober 2026; layanan belum ada
bsr = lambda r_, i: F(KOEF.get((i, CLD), 0)) * HARGA_RAP + UPAH_RAP[(r_, i)] + ALAT_RAP[(r_, i)]
ev0 = sum(F(VOL[(PROY, i)]) * F(str(v)) * bsr(PROY, i) for (r_, i), v in KURVA0.items())
bac = sum(F(VOL[(PROY, i)]) * bsr(PROY, i) for (r_, i) in VOL if r_ == PROY)
biaya0 = (ev0 * F(102, 100)).__round__()
eac0 = biaya0 + (bac - ev0) * F(103, 100) + OVH_RAP[PROY] * (1 - ev0 / bac)
pdpt0 = (F(NILAI[PROY]) * biaya0 / eac0).__round__()
termin0 = NILAI[PROY] // 10                                 # termin desain 10% Desember 2026
um0 = F(NILAI[PROY]) * F(str(UM[PROY])) - F(termin0) * F(str(UM[PROY]))
ret0 = F(termin0) * F(str(RETENSI[PROY]))
neto0 = pdpt0 - termin0
E7_0 = {PROY: dict(VO_SAH_KUM=0, BUKU_PESANAN=NILAI[PROY] - pdpt0, EV_KUM=ev0, BIAYA_KUM=biaya0, PDPT_KUM=pdpt0, TERMIN_KUM=termin0, UM_SALDO=um0,
                   RETENSI_SALDO=ret0, NETO_KONTRAK=neto0, ASET_KONTRAK=max(neto0, 0), LIAB_KONTRAK=max(-neto0, 0),
                   PROVISI_PEML=(F(pdpt0) * F(str(GARANSI[PROY]))).__round__(), RUGI_KONTRAK_SALDO=0)}
for r_ in R7:
    for k_, v in E7_0.get(r_, {k_: 0 for k_ in E7_0[PROY]}).items(): sa(E7 + k_, ix(r=r_), v)
for (r_, i), v in KURVA0.items(): sa(E7 + 'KURVA_S_KUM', ix(r=r_, i=i), v)
STOK7 = {CLD: (30, 1500000)}
for m in M7:
    q, h = STOK7[m]; sa(E7 + 'STOK_UNIT', ix(m=m), q); sa(E7 + 'SALDO_MATERIAL', ix(m=m), q * h); sa(E7 + 'CAD_USANG_BAHAN', ix(m=m), F(q * h) / 100)
sa(E7 + 'SALDO_PENGEMBANGAN', '', 0)
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), ak or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 6000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 24000000); sa('L1.12.AKRUAL', '', 180000000); sa('L1.12.PROVISI', '', 30000000)
sa('L1.14.UTANG_BAHAN', '', 900000000); sa('L1.14.UTANG_LAIN', '', 450000000); sa('L1.14.UM_PEMASOK', '', 15000000)
for k, (hc, gp, tj, lb) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(5, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(10, 100) * F(10, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), round(hc * du * F(5, 12)))
sa('L1.9.LIAB_IMBALAN', '', 1200000000)
sa('L1.13.SALDO_PPN', '', 350000000); sa('L1.13.UTANG_PPH', '', 300000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 38000000)
sa('L1.13.MODAL', '', 2000000000); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP',
         'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU',
         'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.14.UM_PEMASOK': 'UM_BELI',
         'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
         'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA',
         E8 + 'SALDO_BAHAN': 'K8_PERS_HABIS', E8 + 'ASET_BELUM_TAGIH': 'K8_ASET_KONTRAK', E8 + 'PDPT_MUKA': 'K8_LIAB_MUKA', E8 + 'UM_DINAS': 'K8_UM_DINAS',
         E8 + 'SALDO_PENGEMBANGAN': 'K18_ASET_PENGEMBANGAN', E7 + 'SALDO_PENGEMBANGAN': 'K18_ASET_PENGEMBANGAN',
         E7 + 'SALDO_MATERIAL': 'PERS_MATERIAL', E7 + 'CAD_USANG_BAHAN': 'PENYISIHAN_PERS', E7 + 'ASET_KONTRAK': 'ASET_KONTRAK', E7 + 'RETENSI_SALDO': 'PIUTANG_RETENSI',
         E7 + 'LIAB_KONTRAK': 'LIAB_KONTRAK', E7 + 'UM_SALDO': 'UM_KONTRAK', E7 + 'PROVISI_PEML': 'PROVISI_PEMELIHARAAN', E7 + 'RUGI_KONTRAK_SALDO': 'PROVISI_RUGI_KONTRAK'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'UTANG_GAJI', 'UTANG_BPJS', 'UTANG_THR',
          'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA', 'K8_LIAB_MUKA', 'PENYISIHAN_PERS',
          'LIAB_KONTRAK', 'UM_KONTRAK', 'PROVISI_PEMELIHARAAN', 'PROVISI_RUGI_KONTRAK'}
BUKAN_AKUN = {E8 + 'STOK_UNIT', E7 + 'STOK_UNIT', E7 + 'KURVA_S_KUM'} | {E7 + x for x in 'VO_SAH_KUM BUKU_PESANAN EV_KUM BIAYA_KUM PDPT_KUM TERMIN_KUM NETO_KONTRAK'.split()}
TB = {}
for i, x, v in SA:
    if i in BUKAN_AKUN: continue
    a = mapsa[i]; TB[a] = TB.get(a, F(0)) + (-F(v) if a in KREDIT else F(v))
laba = sum(TB.values())                                     # saldo laba pembuka = penyeimbang (kredit)
assert laba > 0, laba
sa('L1.13.SALDO_LABA', '', laba); TB['SALDO_LABA'] = -laba
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
TB0 = [(a, v) for a, v in TB.items() if v != 0]
assert sum(v for _, v in TB0) == 0
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ================================================================== pemeriksaan berkas
rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
reg = {}
for f in os.listdir(OUT + '/paket'):
    if f.startswith('registry'): reg.update({r['id']: r for r in rd(OUT + '/paket/' + f)})
diisi_l3 = {}                                               # sel engine -> anggota tetap pada selektor masuk_ke
for r in reg.values():
    if r['lapis'] == '3' and r['masuk_ke'] and r['tipe'] != 'DIMENSI':
        tuju, _, sel = r['masuk_ke'].partition('[')
        diisi_l3.setdefault(tuju, []).append({kv.split('=')[0]: kv.split('=', 1)[1] for kv in sel.rstrip(']').split(',') if '=' in kv})
lingkup = lambda i: i.split('.')[1] if i.startswith('L2.E') else ('L1' if i.startswith('L1.') else None)
angset = {(a[0], a[1], a[2]) for a in ang}
l3eng = {i: r['masuk_ke'].split('.')[1] for i, r in reg.items() if r['lapis'] == '3' and r['masuk_ke']}
for id_, idx, per, v in IS:
    assert id_ in di and di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), id_
    sel_isi = dict(kv.split('=', 1) for kv in idx.split('|')) if idx else {}
    assert not any(all(sel_isi.get(d) == a for d, a in tetap.items()) for tetap in diisi_l3.get(id_, [])), ('sel engine diisi lapis khusus', id_, idx)
    assert not id_.startswith('L1.17.') and id_ != 'L1.9.HC_KHUSUS', id_
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert per == '*' or per in T
    lk = lingkup(id_) or l3eng.get(id_)
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1)
        if lk: assert (d, lk, a) in angset or (d, 'L1', a) in angset, (id_, kv, lk)
        else: assert any((d, x, a) in angset for x in ('E7', 'E8', 'L1')), (id_, kv)
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS)
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id']: r for r in rd(OUT + '/POS-SALDO.csv')}
for i, x, v in SA:
    dims = [d for d in ps[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
TEKS = ['proyek', 'konsultan', 'lisensi', 'perangkat', 'layanan']   # generik: hanya kata umum
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
print('harga subkon internal per hari orang:', [str(v) for v in HARGA_SUBKON], '| penjualan internal E8 dibaca:', [str(INTERNAL[t]) for t in T])
print('E7 saldo awal proyek: EV', float(ev0), 'biaya', biaya0, 'pendapatan', pdpt0, 'EAC0', float(eac0))
