"""Menulis masukan REKAAN OPS-74 (perusahaan perangkat lunak rekaan, DUA ENGINE), tiga bulan BP Jan-Mar 2027.

  engine E10 (pelanggan berlangganan): langganan perangkat lunak - paket perusahaan (prabayar sebagian, perangkat gerbang bundel, aktivasi, kredit
           SLA), paket usaha kecil dan menengah (pemakaian transaksi berjenjang, subsidi program digitalisasi per transaksi, perangkat akses bundel),
           lisensi perpetual dengan pemeliharaan (basis terpasang di kanal pemeliharaan, penjualan lisensi baru di kanal lisensi). Platform: dua kluster,
           tenaga teknologi per fase (riset, pengembangan dikapitalisasi, pemeliharaan), rilis Maret, pool platform. Kanal milik engine ini: empat kanal
           langganan, lisensi, dan pemeliharaan.
  engine E8 (jam tenaga): jasa implementasi dan kustomisasi (paket kerja modul) dan dukungan berbayar per jam; tiga peran, lingkungan uji dan staging,
           lisensi alat bantu proyek, perjalanan dinas, subkontraktor. Kanal milik engine ini: implementasi dan dukungan berbayar.
Aliran antar-engine: (1) PENJUALAN INTERNAL: 20% paket implementasi di kanal implementasi adalah orientasi (onboarding) pelanggan langganan perusahaan
yang dikerjakan tim implementasi untuk engine langganan (PORSI_INTERNAL E8), dicatat E10 sebagai biaya pasokan (VOL_DISTRIBUSI x BIAYA_PASOKAN_UNIT =
paket internal x harga neto paket), dieliminasi sekali; (2) biaya bersama lapis umum (SDM langsung, tidak langsung, staf, penyusutan PABRIK) dibagi
PORSI_BERSAMA 55% langganan, 45% implementasi; (3) enam kanal dipakai bersama: terdaftar di lapis umum dan kedua engine, kanal milik engine lain kosong
(CEK_KEPEMILIKAN_KANAL); piutang, CKPN, dan PPN per kanal membaca L2.IF jumlah kedua engine.
Lapis umum: baris tanpa kanal dan tanpa skala disalin dari OPS-40, sisanya ditulis ulang. Isian ditulis pada lapis paling khusus (diperiksa di bawah).
Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-74'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E8, E10 = 'L3.OPS74.', 'L2.E8.', 'L2.E10.'
M9, J = 1000000000, 1000000

# ------------------------------------------------------------------ anggota
CE, CU, CL, CP = 'langganan perusahaan', 'langganan usaha kecil dan menengah', 'lisensi perpetual', 'pemeliharaan dan dukungan berulang'
CI, CD = 'implementasi dan kustomisasi', 'dukungan berbayar berbasis jam'
C = [CE, CU, CL, CP, CI, CD]                                             # kanal bersama: daftar dan urutan sama di lapis umum dan kedua engine
ENT, UKM, PERP = 'paket langganan perusahaan', 'paket langganan usaha kecil dan menengah', 'paket lisensi perpetual dengan pemeliharaan'
JD, JT = 'jenjang dasar', 'jenjang tambahan'
GW, AK = 'perangkat gerbang pelanggan', 'perangkat akses pelanggan'
KU, KB = 'kluster server utama', 'kluster penyewa bersama'
YH, YL, YB, YK = 'hosting cloud per penyewa', 'lisensi pihak ketiga per pengguna', 'bagi hasil mitra', 'konektivitas dan interkoneksi'
HR, HP, HM = 'riset', 'pengembangan', 'pemeliharaan'
G10 = ['biaya SDM operasi layanan', 'upah tidak langsung', 'gaji staf layanan', 'penyusutan fasilitas layanan', 'pusat data dan kolokasi',
       'keamanan siber dan kepatuhan', 'pemeliharaan platform dan jaringan', 'asuransi layanan dan tanggung gugat']                  # urutan SUSUN_g E10
KI, AB, MP = 'konsultan implementasi', 'analis bisnis', 'manajer proyek'
IMP, DUK = 'implementasi dan kustomisasi', 'dukungan berbayar berbasis jam'
LAT, STG = 'lisensi alat bantu proyek', 'lingkungan uji dan staging'
G8 = ['upah tidak langsung', 'gaji staf penyelia', 'penyusutan peralatan layanan', 'pemeliharaan dan kalibrasi peralatan', 'kendaraan operasional',
      'akreditasi dan lisensi layanan', 'utilitas operasi', 'asuransi operasi dan tanggung gugat', 'pelatihan dan sertifikasi personel',
      'pemeliharaan fasilitas operasi']                                                                                          # urutan SUSUN_g E8
SRV, PKK, SRB, KDR, PKT = 'server dan perangkat jaringan', 'perangkat kerja konsultan', 'kluster server baru', 'kendaraan operasional', 'peralatan kantor'
SEWA = 'kantor operasi sewa'


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v) if not isinstance(v, F) else v
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
is40 = rd(SUMBER + '/isian.csv')

W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['c', 'L1', c, ''] for c in C]
ang += [['k', 'L1', k, ''] for k in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM')] + [['u', 'L1', u, ''] for u in ('PABRIK', 'JUAL', 'UMUM')]
ang += [['d', 'L1', 'keuangan dan umum', '']]
ang += [['a', 'L1', a, f'L1.11.TUJUAN={t}'] for a, t in ((SRV, 'PABRIK'), (PKK, 'PABRIK'), (SRB, 'PABRIK'), (KDR, 'JUAL'), (PKT, 'UMUM'))]
ang += [['l', 'L1', SEWA, 'L1.12.TUJUAN_SEWA=PABRIK'], ['f', 'L1', 'kredit investasi', 'L1.12.JENIS=BERJANGKA'], ['f', 'L1', 'rekening koran', 'L1.12.JENIS=REVOLVER']]
ang += [['o', 'E10', o, ''] for o in (ENT, UKM, PERP)] + [['c', 'E10', c, ''] for c in C] + [['t', 'E10', t, ''] for t in (JD, JT)]
ang += [['v', 'E10', v, ''] for v in (GW, AK)] + [['w', 'E10', w, ''] for w in (KU, KB)] + [['y', 'E10', y, ''] for y in (YH, YL, YB, YK)]
ang += [['h', 'E10', h, ''] for h in (HR, HP, HM)] + [['g', 'E10', g, ''] for g in G10]
ang += [['r', 'E8', r, ''] for r in (KI, AB, MP)] + [['p', 'E8', p, ''] for p in (IMP, DUK)] + [['c', 'E8', c, ''] for c in C]
ang += [['m', 'E8', LAT, ''], ['s', 'E8', STG, '']] + [['g', 'E8', g, ''] for g in G8]
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ------------------------------------------------------------------ isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'; None dilewati
    if not isinstance(vs, (list, tuple)): vs = [vs] * 3
    if len(set(vs)) == 1:
        if vs[0] is not None: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v is not None: add(id_, idx, t, v)

# ---- lapis umum: salin OPS-40 kecuali baris yang ditulis ulang
TULIS_ULANG = ('L1.8.', 'L1.14.', 'L1.11.', 'L1.12.', 'L1.10.', 'L1.13.PORSI_KENA_PPN', 'L1.13.PORSI_PPN_MASUKAN', 'L1.13.PPH25', 'L1.13.DIVIDEN',
               'L1.13.BAYAR_PPH29', 'L1.13.KOREKSI', 'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN',
               'L1.9.TARIF_JAM_HARIAN', 'L1.9.IMBALAN_KERJA', 'L1.9.BAYAR_PESANGON', 'L1.9.UKUR_ULANG', 'L1.18.BIAYA_BERSAMA', 'L1.15.LAIN_LAIN',
               'L1.15.PDPT_BUNGA')
for r in is40:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], r['indeks'], r['periode'], r['nilai'])
for r in is40:                                                            # sewa: hanya baris tanpa angka skala yang disalin, nama diganti
    if r['id'] in ('L1.12.HARI_AKRUAL', 'L1.12.MASA_MANFAAT', 'L1.12.DISKONTO'):
        add(r['id'], r['indeks'].replace('=forklift sewa', '=' + SEWA), r['periode'], r['nilai'])
add('L1.1.KURS', '', '*', 16200)
# SDM: LANGSUNG = insinyur platform (E10) + konsultan, analis, manajer proyek (E8); TIDAK_LANGSUNG = DevOps dan QA; STAF_PABRIK = kepala tim teknologi
SDM = {'LANGSUNG': (110, 17 * J, 3 * J), 'TIDAK_LANGSUNG': (20, 10 * J, 1500000), 'STAF_PABRIK': (12, 26 * J, 5 * J), 'JUAL': (34, 13 * J, 3 * J),
       'UMUM': (28, 15 * J, 4 * J)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 140000)                           # konsultan kontrak harian per jam
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 30 * J)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 45 * J); add('L1.9.UKUR_ULANG', '', '2027-03', 15 * J)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 40 * J), ('UTIL_KANTOR', 15 * J), ('PROFESIONAL', 90 * J), ('ATK', 6 * J), ('TI', 45 * J), ('KOMUNIKASI', 20 * J),
             ('PERJALANAN', 25 * J), ('IZIN', 20 * J), ('ASURANSI', 10 * J), ('BANK', 5 * J)):
    add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 200 * J)
add('L1.12.PROVISI_BEBAN', '', '2027-02', 80 * J); add('L1.12.PROVISI_PAKAI', '', '2027-03', 30 * J)     # klaim pelanggan atas kebocoran data uji
add('L1.15.LAIN_LAIN', '', '2027-03', 15 * J)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 12 * J)
# beban penjualan: promosi dan acara pengguna; komisi pelanggan baru = aset komisi E10; tanpa komisi lapis umum dan tanpa ongkos kirim
addb('L1.8.PROMOSI_DASAR', '', (650 * J, 500 * J, 750 * J))
CKD = {CE: (0.01, 30), CU: (0.03, 10), CL: (0.01, 45), CP: (0.01, 30), CI: (0.02, 45), CD: (0.01, 30)}
for c, (ck, dso) in CKD.items():
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.9)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 30)
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    SRV: ('PABRIK', 60, 600 * J, '2023-07', 14 * M9, 5 * M9),
    PKK: ('PABRIK', 48, None, '2024-01', 4 * M9, 2500 * J),
    SRB: ('PABRIK', 60, 300 * J, None, None, None),
    KDR: ('JUAL', 96, 150 * J, '2023-01', 1100 * J, 550 * J),
    PKT: ('UMUM', 48, None, '2025-01', 800 * J, 400 * J)}
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a=SRB), '2027-01', 2400 * J); add('L1.11.CAPEX', ix(a=SRB), '2027-02', 1200 * J)
add('L1.11.BULAN_SIAP', ix(a=SRB), '*', '2027-03')                    # kluster baru siap Maret: kapasitas platform naik
add('L1.11.BULAN_LEPAS', ix(a=KDR), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a=KDR), '2027-03', 600 * J)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 360 * J)                    # premi asuransi tanggung gugat profesi dan siber setahun
add('L1.12.TUJUAN_SEWA', ix(l=SEWA), '*', 'PABRIK')
add('L1.12.MULAI_SEWA', ix(l=SEWA), '*', '2027-02'); add('L1.12.MASA_SEWA', ix(l=SEWA), '*', 36)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l=SEWA), t, 110 * J)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.095), ('rekening koran', 'REVOLVER', 0.11)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 400 * J)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 10 * M9); add('L1.12.KAS_MIN', '', '*', 3 * M9)
for t in T: add('L1.13.PPH25', '', t, 700 * J); add('L1.13.KOREKSI', '', t, 30 * J)
for t, v in zip(T, (310 * J, 325 * J, 335 * J)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 800 * J); add('L1.13.DIVIDEN', '', '2027-03', 6 * M9)

# ================================================================== ENGINE E10 (langganan) - semua sel lewat lapis khusus kecuali tarif pool
# kapasitas: dua kluster; Maret kluster baru siap (kapasitas naik) -> utilisasi di bawah normal, kapasitas menganggur
add(K3 + 'MUATAN_PEL_E10', ix(o=ENT), '*', 20); add(K3 + 'MUATAN_PEL_E10', ix(o=UKM), '*', 1); add(K3 + 'MUATAN_PEL_E10', ix(o=PERP), '*', 2)
add(K3 + 'PORSI_SEGMEN_E10', ix(o=ENT, w=KU), '*', 0.7); add(K3 + 'PORSI_SEGMEN_E10', ix(o=ENT, w=KB), '*', 0.3)
add(K3 + 'PORSI_SEGMEN_E10', ix(o=UKM, w=KB), '*', 1); add(K3 + 'PORSI_SEGMEN_E10', ix(o=PERP, w=KU), '*', 1)
addb(K3 + 'KAP_JARINGAN_E10', ix(w=KU), (7400, 7400, 10000)); addb(K3 + 'KAP_JARINGAN_E10', ix(w=KB), (10500, 10500, 14000))
# pelanggan dan harga
addb(K3 + 'PEL_BARU_E10', ix(o=ENT, c=CE), (12, 8, 15)); addb(K3 + 'PEL_BARU_E10', ix(o=UKM, c=CU), (320, 240, 380))
add(K3 + 'CHURN_PCT_E10', ix(o=ENT), '*', 0.008); addb(K3 + 'CHURN_PCT_E10', ix(o=UKM), (0.028, 0.032, 0.026)); add(K3 + 'CHURN_PCT_E10', ix(o=PERP), '*', 0.005)
add(K3 + 'PORSI_AKTIF_BARU_E10', ix(o=ENT), '*', 0.5); add(K3 + 'PORSI_AKTIF_BARU_E10', ix(o=UKM), '*', 0.5)
addb(K3 + 'ARPU_E10', ix(o=ENT, c=CE), (16 * J, 16 * J, 16500000)); add(K3 + 'ARPU_E10', ix(o=UKM, c=CU), '*', 450000)   # kenaikan harga paket perusahaan Maret
add(K3 + 'DISKON_PCT_E10', ix(o=ENT, c=CE), '*', 0.05); addb(K3 + 'DISKON_PCT_E10', ix(o=UKM, c=CU), (0.1, 0.08, 0.12))
# pemakaian transaksi berjenjang paket usaha kecil (di atas biaya paket) dan subsidi program digitalisasi per transaksi
add(K3 + 'VOL_PEL_E10', ix(o=UKM, c=CU), '*', 1400)
add(K3 + 'BATAS_BAWAH_E10', ix(o=UKM, t=JD), '*', 0); add(K3 + 'BATAS_ATAS_E10', ix(o=UKM, t=JD), '*', 1000)
add(K3 + 'BATAS_BAWAH_E10', ix(o=UKM, t=JT), '*', 1000)                 # batas atas jenjang tertinggi kosong = tanpa batas
add(K3 + 'TARIF_JENJANG_E10', ix(o=UKM, t=JD), '*', 25); add(K3 + 'TARIF_JENJANG_E10', ix(o=UKM, t=JT), '*', 15)
add(K3 + 'KOMPENSASI_UNIT_E10', ix(o=UKM, c=CU), '*', 10)
# lisensi perpetual: penjualan baru di kanal lisensi; basis terpasang lama di kanal pemeliharaan
addb(K3 + 'LIS_BARU_E10', ix(o=PERP, c=CL), (4, 2, 5))
add(K3 + 'HARGA_LISENSI_E10', ix(o=PERP, c=CL), '*', 450 * J); add(K3 + 'HARGA_LISENSI_E10', ix(o=PERP, c=CP), '*', 450 * J)
add(K3 + 'PORSI_PEMELIHARAAN_E10', ix(o=PERP), '*', 0.2)
# SLA: gangguan kluster utama Februari
addb(K3 + 'MENIT_HENTI_E10', ix(o=ENT), (20, 130, 30)); add(K3 + 'MENIT_TARGET_E10', ix(o=ENT), '*', 45); add(K3 + 'TARIF_KREDIT_E10', ix(o=ENT), '*', 6000)
# perangkat bundel dan aktivasi
add(K3 + 'PERANGKAT_BARU_E10', ix(o=ENT, v=GW), '*', 1); add(K3 + 'PERANGKAT_BARU_E10', ix(o=UKM, v=AK), '*', 1)
add(K3 + 'PORSI_DIJUAL_E10', ix(v=GW), '*', 0.3); add(K3 + 'PORSI_DIJUAL_E10', ix(v=AK), '*', 0.8)
add(K3 + 'BAYAR_PERANGKAT_E10', ix(o=ENT, v=GW), '*', 5 * J); add(K3 + 'BAYAR_PERANGKAT_E10', ix(o=UKM, v=AK), '*', 300000)
add(K3 + 'SSP_PERANGKAT_E10', ix(v=GW), '*', 15 * J); add(K3 + 'SSP_PERANGKAT_E10', ix(v=AK), '*', 600000)
add(K3 + 'SSP_BERULANG_E10', ix(o=ENT), '*', 384 * J); add(K3 + 'SSP_BERULANG_E10', ix(o=UKM), '*', 5400000)
add(K3 + 'KOMITMEN_KONTRAK_E10', ix(o=ENT), '*', 360 * J); add(K3 + 'KOMITMEN_KONTRAK_E10', ix(o=UKM), '*', 5 * J)
add(K3 + 'UMUR_PELANGGAN_E10', ix(o=ENT), '*', 60); add(K3 + 'UMUR_PELANGGAN_E10', ix(o=UKM), '*', 30); add(K3 + 'UMUR_PELANGGAN_E10', ix(o=PERP), '*', 120)
add(K3 + 'BIAYA_AKTIVASI_E10', ix(o=ENT, c=CE), '*', 15 * J); add(K3 + 'BIAYA_AKTIVASI_E10', ix(o=UKM, c=CU), '*', 250000)
# prabayar, belum ditagih, pungutan
add(K3 + 'PORSI_PRABAYAR_E10', ix(o=ENT), '*', 0.4); add(K3 + 'PORSI_PRABAYAR_E10', ix(o=UKM), '*', 0.5)
add(K3 + 'HARI_MUKA_E10', ix(o=ENT), '*', 90); add(K3 + 'HARI_MUKA_E10', ix(o=UKM), '*', 30)
add(K3 + 'PORSI_KEDALUWARSA_E10', ix(o=UKM), '*', 0.02)
add(K3 + 'HARI_BELUM_TAGIH_E10', ix(o=ENT), '*', 15); add(K3 + 'HARI_BELUM_TAGIH_E10', ix(o=UKM), '*', 5)
add(K3 + 'PUNGUTAN_PCT_E10', ix(c=CE), '*', 0.005); add(K3 + 'PUNGUTAN_PCT_E10', ix(c=CU), '*', 0.005)
add(K3 + 'HARI_BAYAR_PUNGUTAN_E10', '', '*', 30)
# pengadaan perangkat
addb(K3 + 'HARGA_USD_E10', ix(v=GW), (420, 420, 410)); add(K3 + 'HARGA_LOKAL_E10', ix(v=AK), '*', 250000)
add(K3 + 'DIO_PERANGKAT_E10', ix(v=GW), '*', 30); add(K3 + 'DIO_PERANGKAT_E10', ix(v=AK), '*', 20)
add(K3 + 'HARGA_PASANG_E10', ix(v=GW), '*', 6500000); add(K3 + 'HARGA_PASANG_E10', ix(v=AK), '*', 260000)
add(K3 + 'UMUR_PERANGKAT_E10', ix(v=GW), '*', 48); add(K3 + 'UMUR_PERANGKAT_E10', ix(v=AK), '*', 36)
# tenaga teknologi dan perangkat lunak: pengembangan modul baru dikapitalisasi (tonggak terpenuhi 2026), rilis umum Maret
addb(K3 + 'JAM_FASE_E10', ix(h=HR), (600, 550, 600)); addb(K3 + 'JAM_FASE_E10', ix(h=HP), (2400, 2600, 2200)); addb(K3 + 'JAM_FASE_E10', ix(h=HM), (1500, 1400, 1600))
addb(K3 + 'JAM_OPERASI_E10', '', (3200, 3000, 3300)); add(K3 + 'JAM_PRODUKTIF_E10', '', '*', 150)
add(K3 + 'PORSI_KAPITAL_E10', ix(h=HP), '*', 1)
add(K3 + 'PORSI_RILIS_E10', '', '2027-03', 0.6); add(K3 + 'UMUR_MANFAAT_E10', '', '*', 36)
# komisi
add(K3 + 'KOMISI_UNIT_E10', ix(o=ENT, c=CE), '*', 25 * J); add(K3 + 'KOMISI_UNIT_E10', ix(o=UKM, c=CU), '*', 300000)
add(K3 + 'PORSI_PERPANJANG_E10', ix(o=ENT), '*', 0.03); add(K3 + 'KOMISI_PERP_UNIT_E10', ix(o=ENT), '*', 4 * J)
# biaya per pemakaian, dukungan, pasokan
for (o, y), v in {(ENT, YH): 20, (UKM, YH): 1, (PERP, YH): 2, (ENT, YL): 50, (UKM, YL): 3, (UKM, YB): 0.3, (ENT, YK): 1}.items():
    add(K3 + 'PAKAI_BIAYA_E10', ix(o=o, y=y), '*', v)
addb(K3 + 'HARGA_BIAYA_E10', ix(y=YH), (110000, 110000, 105000)); add(K3 + 'HARGA_BIAYA_E10', ix(y=YL), '*', 32000)
add(K3 + 'HARGA_BIAYA_E10', ix(y=YB), '*', 90000); add(K3 + 'HARGA_BIAYA_E10', ix(y=YK), '*', 400000)
for o, tk, bt in ((ENT, 2, 250000), (UKM, 0.15, 60000), (PERP, 1.5, 300000)):
    add(K3 + 'TIKET_PER_PEL_E10', ix(o=o), '*', tk); add(K3 + 'BIAYA_TIKET_E10', ix(o=o), '*', bt)
# pasokan orientasi dari engine implementasi: paket internal = 20% volume ditagih kanal implementasi; harga = harga neto paket (diskon 5%, potongan SLA 1%)
HARGA_IMP, DISK_IMP, SLA_IMP = 60 * J, F(5, 100), F(1, 100)
VOL_IMP = [45, 35, 50]                                                 # Maret: permintaan 55, 5 ditolak (kapasitas)
PORSI_INT = F(1, 5)
addb(K3 + 'VOL_DISTRIBUSI_E10', '', [v * PORSI_INT for v in VOL_IMP])
add(K3 + 'BIAYA_PASOKAN_UNIT_E10', '', '*', HARGA_IMP * (1 - DISK_IMP) * (1 - SLA_IMP))
# pool platform
for k, v in (('PUSAT_DATA', 320 * J), ('KEAMANAN', 160 * J), ('PEML_PLATFORM', 110 * J), ('ASURANSI', 35 * J)): add(K3 + f'POOL_{k}_DASAR_E10', '', '*', v)
for g, v in {'biaya SDM operasi layanan': 0.2, 'upah tidak langsung': 0.1, 'pusat data dan kolokasi': 0.4, 'pemeliharaan platform dan jaringan': 0.3}.items():
    add(K3 + 'POOL_VAR_PCT_E10', ix(g=g), '*', v)
add(K3 + 'KAP_NORMAL_E10', '', '*', 0.75)
for o, jo, jm, ls in ((ENT, 1800, 60000, 300), (UKM, 1200, 40000, 200), (PERP, 200, 6000, 50)):
    add(K3 + 'JAM_ORANG_PLAN_E10', ix(o=o), '*', jo); add(K3 + 'LUAS_PLAN_E10', ix(o=o), '*', ls)
    addb(K3 + 'JAM_MESIN_PLAN_E10', ix(o=o), (jm, round(jm * 0.95), round(jm * 1.05)))
# garansi dan kontrak merugi
add(K3 + 'GARANSI_PCT_E10', ix(o=ENT), '*', 0.02); add(K3 + 'GARANSI_PCT_E10', ix(o=UKM), '*', 0.02); add(K3 + 'GARANSI_PCT_E10', ix(o=PERP), '*', 0.01)
add(K3 + 'PORSI_SELESAI_GARANSI_E10', '', '*', 0.2)
add(K3 + 'BEBAN_RUGI_KONTRAK_E10', '', '2027-02', 150 * J); add(K3 + 'PAKAI_RUGI_KONTRAK_E10', '', '2027-03', 50 * J)   # kontrak harga tetap dengan SLA berat
add(K3 + 'PORSI_BERSAMA_E10', '', '*', 0.55)
# engine E10: hanya sel tanpa pengisi lapis khusus
add(E10 + 'POOL_PUSAT_DATA_TARIF', '', '*', 2500); add(E10 + 'POOL_PEML_PLATFORM_TARIF', '', '*', 5000)   # per jam server; per pelanggan ditagih

# ================================================================== ENGINE E8 (implementasi) - semua sel lewat lapis khusus kecuali tarif pool
for r_, po, js, ab, lb, hh in ((KI, 0.28, 8, 1.5, 300, 3), (AB, 0.11, 8, 1, 60, None), (MP, 0.06, 8, 1, 40, None)):
    add(K3 + 'PORSI_PERAN_E8', ix(r=r_), '*', po); add(K3 + 'JAM_SHIFT_E8', ix(r=r_), '*', js); add(K3 + 'HARI_ABSEN_E8', ix(r=r_), '*', ab)
    add(K3 + 'JAM_LEMBUR_E8', ix(r=r_), '*', lb)
    if hh: add(K3 + 'HC_HARIAN_R_E8', ix(r=r_), '*', hh)
add(K3 + 'UNIT_ALAT_E8', ix(s=STG), '*', 6); add(K3 + 'JAM_OPERASI_ALAT_E8', ix(s=STG), '*', 20); add(K3 + 'HENTI_ALAT_PCT_E8', ix(s=STG), '*', 0.05)
add(K3 + 'JAM_ALAT_UNIT_E8', ix(p=IMP, s=STG), '*', 40); add(K3 + 'JAM_ALAT_UNIT_E8', ix(p=DUK, s=STG), '*', 0.2)
for (p, r_), v in {(IMP, KI): 80, (IMP, AB): 34, (IMP, MP): 14, (DUK, KI): 1, (DUK, MP): 0.05}.items(): add(K3 + 'JAM_UNIT_E8', ix(p=p, r=r_), '*', v)
add(K3 + 'ULANG_PCT_E8', ix(p=IMP), '*', 0.05); add(K3 + 'QC_PCT_E8', ix(p=IMP), '*', 0.08); add(K3 + 'QC_PCT_E8', ix(p=DUK), '*', 0.03)
add(K3 + 'TUNGGU_PCT_E8', ix(p=IMP), '*', 0.06)
addb(K3 + 'PERMINTAAN_E8', ix(p=IMP, c=CI), (45, 35, 55)); addb(K3 + 'TOLAK_UNIT_E8', ix(p=IMP, c=CI), (0, 0, 5))
addb(K3 + 'PERMINTAAN_E8', ix(p=DUK, c=CD), (1100, 800, 1250))
addb(K3 + 'VOL_TAK_TAGIH_E8', ix(p=IMP, c=CI), (2, 1, 2))               # perbaikan pasca-tayang tanpa tagihan
add(K3 + 'HARGA_E8', ix(p=IMP, c=CI), '*', HARGA_IMP); add(K3 + 'HARGA_E8', ix(p=DUK, c=CD), '*', 450000)
add(K3 + 'DISKON_PCT_E8', ix(p=IMP, c=CI), '*', DISK_IMP)
add(K3 + 'POTONGAN_SLA_PCT_E8', ix(p=IMP, c=CI), '*', SLA_IMP); add(K3 + 'POTONGAN_SLA_PCT_E8', ix(p=DUK, c=CD), '*', 0.02)
add(K3 + 'TAGIH_DINAS_PCT_E8', ix(p=IMP), '*', 0.6)
add(K3 + 'HARI_BELUM_TAGIH_E8', ix(c=CI), '*', 12); add(K3 + 'HARI_BELUM_TAGIH_E8', ix(c=CD), '*', 20)
addb(K3 + 'UM_KONTRAK_TERIMA_E8', ix(c=CI), (600 * J, None, 450 * J))
addb(K3 + 'BEBAN_JUAL_LAIN_E8', ix(c=CI), (35 * J, 30 * J, 40 * J))   # demo dan prapenjualan proyek
add(K3 + 'RESEP_E8', ix(p=IMP, m=LAT), '*', 1); add(K3 + 'SELISIH_PAKAI_E8', ix(m=LAT), '*', 0.02)
addb(K3 + 'HARGA_USD_E8', ix(m=LAT), (150, 150, 155)); add(K3 + 'DIO_BAHAN_E8', ix(m=LAT), '*', 15)
add(K3 + 'DINAS_UNIT_E8', ix(p=IMP), '*', 3); add(K3 + 'TARIF_DINAS_E8', ix(p=IMP), '*', 2500000); add(K3 + 'HARI_UM_DINAS_E8', '', '*', 10)
add(K3 + 'SUBKON_UNIT_E8', ix(p=IMP), '*', 4 * J)
add(K3 + 'BIAYA_LAIN_E8', ix(p=IMP), '2027-02', 40 * J)                 # rekrutmen konsultan
for k, v in (('PEML_ALAT', 25 * J), ('KENDARAAN', 20 * J), ('LISENSI', 45 * J), ('UTIL_OPS', 15 * J), ('ASURANSI_OPS', 12 * J), ('PELATIHAN', 40 * J),
             ('PEML_FASILITAS', 10 * J)):
    add(K3 + f'POOL_{k}_DASAR_E8', '', '*', v)
for g, v in {'upah tidak langsung': 0.2, 'pemeliharaan dan kalibrasi peralatan': 0.3, 'kendaraan operasional': 0.5, 'utilitas operasi': 0.5}.items():
    add(K3 + 'POOL_VAR_PCT_E8', ix(g=g), '*', v)
add(K3 + 'KAP_NORMAL_E8', '', '*', 0.85)
add(K3 + 'LUAS_JASA_E8', ix(p=IMP), '*', 400); add(K3 + 'LUAS_JASA_E8', ix(p=DUK), '*', 150)
add(K3 + 'PORSI_BERSAMA_E8', '', '*', 0.45)
add(K3 + 'PORSI_INTERNAL_E8', ix(c=CI), '*', PORSI_INT)
addb(K3 + 'PORSI_KAPITAL_E8', '', (None, 0.1, 0.1)); add(K3 + 'MASA_AMORT_PENGEMBANGAN_E8', '', '*', 36)   # akselerator implementasi yang dapat dipakai ulang
# engine E8: hanya sel tanpa pengisi lapis khusus
add(E8 + 'POOL_PEML_ALAT_TARIF', '', '*', 3000); add(E8 + 'POOL_KENDARAAN_TARIF', '', '*', 2000)   # per jam alat; per jam orang
addb(E8 + 'POOL_UTIL_OPS_TARIF', '', (1500, 1500, 1600))                                       # per jam alat
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo awal dan neraca saldo pembuka 31 Des 2026
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 12 * M9)
PIUT = {CE: 7500 * J, CU: 600 * J, CL: 2200 * J, CP: 1300 * J, CI: 2800 * J, CD: 500 * J}
for c, p in PIUT.items(): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), F(p) * F(str(CKD[c][0])))
# E10
sa(E10 + 'PEL_AKHIR', ix(o=ENT, c=CE), 420); sa(E10 + 'PEL_AKHIR', ix(o=UKM, c=CU), 6500); sa(E10 + 'PEL_AKHIR', ix(o=PERP, c=CP), 160)
sa(E10 + 'ARPU_BP', ix(o=ENT, c=CE), 16 * J); sa(E10 + 'ARPU_BP', ix(o=UKM, c=CU), 450000)
sa(E10 + 'LIS_TERPASANG', ix(o=PERP, c=CP), 160); sa(E10 + 'LIS_TERPASANG', ix(o=PERP, c=CL), 0)
sa(E10 + 'ASET_BUNDEL', ix(o=ENT, c=CE), 600 * J); sa(E10 + 'ASET_BUNDEL', ix(o=UKM, c=CU), 150 * J)
sa(E10 + 'SALDO_AKTIVASI', ix(o=ENT, c=CE), 900 * J); sa(E10 + 'SALDO_AKTIVASI', ix(o=UKM, c=CU), 120 * J)
sa(E10 + 'SALDO_MUKA', ix(o=ENT, c=CE), 7600 * J); sa(E10 + 'SALDO_MUKA', ix(o=UKM, c=CU), 1500 * J)
sa(E10 + 'ASET_BELUM_TAGIH', ix(o=ENT, c=CE), 1900 * J); sa(E10 + 'ASET_BELUM_TAGIH', ix(o=UKM, c=CU), 250 * J)
sa(E10 + 'ASET_KOMISI', ix(o=ENT, c=CE), 3200 * J); sa(E10 + 'ASET_KOMISI', ix(o=UKM, c=CU), 500 * J)
sa(E10 + 'SALDO_PUNGUTAN', '', 50 * J)
sa(E10 + 'STOK_UNIT', ix(v=GW), 15); sa(E10 + 'SALDO_PERANGKAT', ix(v=GW), 15 * 420 * 16200)
sa(E10 + 'STOK_UNIT', ix(v=AK), 400); sa(E10 + 'SALDO_PERANGKAT', ix(v=AK), 400 * 250000)
sa(E10 + 'ASET_PERANGKAT', ix(v=GW), 2500 * J); sa(E10 + 'ASET_PERANGKAT', ix(v=AK), 600 * J)
sa(E10 + 'ASET_PL_SIAP', '', 7200 * J); sa(E10 + 'ASET_PL_DEV', '', 2500 * J)
sa(E10 + 'SALDO_GARANSI', '', 60 * J); sa(E10 + 'PROVISI_RUGI', '', 0)
# E8
sa(E8 + 'ASET_BELUM_TAGIH', ix(c=CI), 900 * J); sa(E8 + 'ASET_BELUM_TAGIH', ix(c=CD), 250 * J)
sa(E8 + 'PDPT_MUKA', ix(c=CI), 400 * J)
sa(E8 + 'STOK_UNIT', ix(m=LAT), 20); sa(E8 + 'SALDO_BAHAN', ix(m=LAT), 20 * 150 * 16200)
sa(E8 + 'UM_DINAS', '', 25 * J); sa(E8 + 'SALDO_PENGEMBANGAN', '', 0)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 15 * M9); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', 90 * J); sa('L1.12.AKRUAL', '', 900 * J); sa('L1.12.PROVISI', '', 100 * J)
sa('L1.14.UTANG_BAHAN', '', 1600 * J); sa('L1.14.UTANG_LAIN', '', 1100 * J)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 3 * M9)
sa('L1.13.SALDO_PPN', '', 1100 * J); sa('L1.13.UTANG_PPH', '', 800 * J); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 300 * J)
sa('L1.13.MODAL', '', 15 * M9); sa('L1.13.AKUM_OCI', '', 0)

# akun TB dari kolom akun_penampung registry (nama akun -> kunci AKUN-TB); kuantitas dan tarif tanpa akun
akun = {r['nama']: (r['kunci'], r['jenis']) for r in rd(OUT + '/AKUN-TB.csv')}
reg = {}
for f in os.listdir(OUT + '/paket'):
    if f.startswith('registry'): reg.update({r['id']: r for r in rd(OUT + '/paket/' + f)})
LAMA = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP',
        'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA',
        'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
        'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
        'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
jenis = {k: j for k, j in akun.values()}
def akun_dari(i):
    if i in LAMA: return LAMA[i]
    ap = reg[i]['akun_penampung']
    return akun[ap[3:]][0] if ap.startswith('TB:') else None
KREDIT = lambda a: jenis[a] in ('liabilitas', 'ekuitas') or a in ('CKPN', 'AKUM')
TB0d = {}
for id_, idx, v in SA:
    a = akun_dari(id_)
    if a is None: continue
    TB0d[a] = TB0d.get(a, F(0)) + (-F(v) if KREDIT(a) else F(v))
laba = sum(TB0d.values())                         # saldo laba pembuka = penyeimbang (kredit)
assert laba > 0, laba
sa('L1.13.SALDO_LABA', '', laba); TB0d['SALDO_LABA'] = -laba
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
TB0 = [(a, v) for a, v in TB0d.items() if v != 0]
assert sum(v for _, v in TB0) == 0
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ------------------------------------------------------------------ pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
diisi_l3 = {}                                       # sel engine -> anggota tetap pada selektor masuk_ke (kosong = semua sel)
for r in reg.values():
    if r['lapis'] == '3' and r['masuk_ke'] and r['tipe'] != 'DIMENSI':
        tuju, _, sel = r['masuk_ke'].partition('[')
        diisi_l3.setdefault(tuju, []).append({kv.split('=')[0]: kv.split('=')[1] for kv in sel.rstrip(']').split(',') if '=' in kv})
lk_ang = {}
for d, lk, a, _ in ang: lk_ang.setdefault(d, {}).setdefault(lk, set()).add(a)
def lingkup(i):                                     # lingkup baris isian: engine baris L2, engine tujuan masuk_ke untuk L3, selain itu L1
    if i.startswith('L2.E'): return i.split('.')[1]
    if i.startswith(K3): return reg[i]['masuk_ke'].split('.')[1]
    return 'L1'
for id_, idx, per, v in IS:
    assert id_ in di and di[id_]['tipe'] in ('ASUMSI', 'AKTUAL'), id_
    sel_isi = dict(kv.split('=', 1) for kv in idx.split('|')) if idx else {}
    assert not any(all(sel_isi.get(d) == a for d, a in tetap.items()) for tetap in diisi_l3.get(id_, [])), ('sel engine diisi lapis khusus', id_, idx)
    dims = [d for d in di[id_]['dimensi'].split(',') if d and d != '-']
    got = [kv.split('=')[0] for kv in idx.split('|')] if idx else []
    assert got == dims, (id_, got, dims)
    assert per == '*' or per in T
    for kv in (idx.split('|') if idx else []):
        d, a = kv.split('=', 1); lks = lk_ang[d]; lk = lingkup(id_) if lingkup(id_) in lks else 'L1'
        assert a in lks[lk], (id_, kv, lk)
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS)
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id']: r for r in rd(OUT + '/POS-SALDO.csv')}
for id_, idx, _ in SA:
    assert id_ in ps, id_
    dims = [d for d in ps[id_]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in idx.split('|')] if idx else []) == dims, (id_, idx, dims)
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
