"""Menulis masukan REKAAN OPS-49 (rumah sakit umum rekaan, DUA ENGINE), tiga bulan BP Jan-Mar 2027.
  engine E5 (kapasitas per satuan waktu): rawat inap - hari rawat per tipe kamar, visite dokter dan tindakan keperawatan harian,
           BMHP bangsal dan makanan pasien, energi bangsal, pool fasilitas bangsal.
  engine E8 (jam tenaga layanan): rawat jalan, laboratorium, radiologi, kamar operasi, dan farmasi untuk semua penjamin
           (termasuk pasien rawat inap), jasa medis dokter mitra, reagen, obat, BMHP kamar operasi, dan implan.
Aliran antar-engine (catatan L3.OPS49.ALIRAN): (1) biaya bersama lapis umum (SDM langsung, SDM tidak langsung, staf, penyusutan
gedung dan alat) dibagi PORSI_BERSAMA 45% rawat inap / 55% layanan (jumlah 100%); (2) penjamin (kanal) dipakai bersama: piutang,
CKPN, komisi TPA, dan listing per penjamin di lapis umum menjumlah kedua engine; (3) tidak ada penjualan internal (registry
menyatakan porsi internal kedua engine kosong).
Lapis umum berangkat dari masukan OPS-40 (seperti OPS-48): baris tanpa kanal disalin, nama aset dan sewa diganti, besaran SDM,
aset, pinjaman, pajak, dan dividen ditulis ulang sesuai skala rumah sakit. Jasa kesehatan bukan objek PPN: porsi kena PPN dan
porsi PPN masukan dikreditkan nol. Anggota ditulis PER LINGKUP (E5, E8, L1). Isian ditulis pada lapis paling khusus.
Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-49'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E5, E8 = 'L3.OPS49.', 'L2.E5.', 'L2.E8.'

# ------------------------------------------------------------------ anggota
BPJS, ASR, PRS, UMM = 'pasien BPJS', 'asuransi swasta', 'perusahaan', 'pasien umum'
C = [BPJS, ASR, PRS, UMM]                                   # penjamin, dipakai kedua engine
STD, MNG, UTM, ICU = 'kamar kelas standar', 'kamar kelas menengah', 'kamar kelas utama', 'ruang intensif'
TK = [STD, MNG, UTM, ICU]
VIS, TKP = 'visite dokter rawat inap', 'tindakan keperawatan harian'
Q = [VIS, TKP]
BMB, MKN = 'BMHP bangsal', 'makanan pasien'
M5 = [BMB, MKN]
LST, GAS = 'listrik bangsal', 'gas medis'
J5 = [LST, GAS]
DOK, PRW, ANL = 'dokter spesialis', 'perawat poli dan penunjang', 'analis dan radiografer'
R8 = [DOK, PRW, ANL]
RJ, LAB, RAD, OPR, FAR = 'kunjungan rawat jalan', 'pemeriksaan laboratorium', 'pemeriksaan radiologi', 'tindakan operasi', 'resep farmasi'
P8 = [RJ, LAB, RAD, OPR, FAR]
RGN, OBT, BOK, IMP = 'reagen laboratorium', 'obat farmasi', 'BMHP kamar operasi', 'implan'
M8 = [RGN, OBT, BOK, IMP]
ANZ, ALR, KOK = 'analyzer laboratorium', 'alat radiologi', 'kamar operasi'
S8 = [ANZ, ALR, KOK]
BASIS = {STD: 'BULANAN', MNG: 'BULANAN', UTM: 'BULANAN', ICU: 'JAM'}   # perawat tambahan ruang intensif dibayar per jam
G5 = ['SDM tidak langsung', 'staf operasi', 'penyusutan aset operasi', 'listrik fasilitas', 'air dan utilitas', 'pemeliharaan peralatan',
      'pemeliharaan bangunan', 'kebersihan dan keamanan', 'keselamatan dan mutu', 'asuransi operasi']          # urutan SUSUN_g E5
G8 = ['upah tidak langsung', 'gaji staf penyelia', 'penyusutan peralatan layanan', 'pemeliharaan dan kalibrasi peralatan', 'kendaraan operasional',
      'akreditasi dan lisensi layanan', 'utilitas operasi', 'asuransi operasi dan tanggung gugat', 'pelatihan dan sertifikasi personel',
      'pemeliharaan fasilitas operasi']                                                                       # urutan SUSUN_g E8
GANTI = {'bangunan gudang berpendingin': 'gedung rumah sakit', 'mesin pendingin': 'alat medis dan instalasi gedung', 'rak dan pendingin baru': 'CT scan baru',
         'forklift sewa': 'genset sewa'}


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


def ganti(idx):
    for a, b in GANTI.items(): idx = idx.replace('=' + a, '=' + b)
    return idx


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang40 = rd(SUMBER + '/anggota.csv'); is40 = rd(SUMBER + '/isian.csv')

# ---------------------------------------------------------------- periode, anggota (per lingkup)
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['t', 'E5', t, f'L2.E5.BASIS_UPAH={BASIS[t]}'] for t in TK] + [['c', 'E5', c, ''] for c in C] + [['q', 'E5', q, ''] for q in Q]
ang += [['m', 'E5', m, ''] for m in M5] + [['j', 'E5', j, ''] for j in J5] + [['g', 'E5', g, ''] for g in G5]
ang += [['p', 'E8', x, ''] for x in P8] + [['c', 'E8', x, ''] for x in C] + [['r', 'E8', x, ''] for x in R8]
ang += [['s', 'E8', x, ''] for x in S8] + [['m', 'E8', x, ''] for x in M8] + [['g', 'E8', g, ''] for g in G8]
ang += [['c', 'L1', c, ''] for c in C]                       # penjamin bersama di lapis umum (piutang, CKPN, komisi, listing)
for a in ang40:                                              # dimensi lapis umum dari OPS-40
    if a['lingkup'] != 'L1': continue
    ang.append([a['dimensi'], a['lingkup'], GANTI.get(a['anggota'], a['anggota']), a['atribut']])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

# ---------------------------------------------------------------- isian
IS = []
def add(id_, idx, per, v): IS.append([id_, idx, per, v if isinstance(v, str) else num(v)])
def addb(id_, idx, vs):                         # isian per bulan; sama semua bulan -> '*'
    if len(set(vs)) == 1: add(id_, idx, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v is not None: add(id_, idx, t, v)

# ================= lapis umum: salin OPS-40 kecuali baris yang ditulis ulang
TULIS_ULANG = ('L1.8.', 'L1.14.', 'L1.11.', 'L1.12.JENIS', 'L1.12.BUNGA_PCT', 'L1.12.ANGSURAN', 'L1.12.PLAFON', 'L1.12.KAS_MIN', 'L1.12.PREPAID_BAYAR',
               'L1.12.BAYAR_SEWA', 'L1.13.PORSI_KENA_PPN', 'L1.13.PORSI_PPN_MASUKAN', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.13.BAYAR_PPH29', 'L1.13.KOREKSI',
               'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.9.TARIF_JAM_HARIAN', 'L1.9.IMBALAN_KERJA',
               'L1.9.BAYAR_PESANGON', 'L1.10.', 'L1.18.BIAYA_BERSAMA', 'L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI', 'L1.15.LAIN_LAIN', 'L1.15.PDPT_BUNGA')
for r in is40:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
# SDM: LANGSUNG = perawat bangsal (rawat inap) + dokter, perawat poli, analis (layanan); tidak langsung = gizi, laundry, admisi, rekam medis
SDM = {'LANGSUNG': (150, 6200000, 900000), 'TIDAK_LANGSUNG': (70, 4400000, 500000), 'STAF_PABRIK': (16, 12000000, 2000000), 'JUAL': (6, 7500000, 1500000),
       'UMUM': (24, 10000000, 2500000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 32000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 20000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 15000000)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 0), ('UTIL_KANTOR', 8000000), ('PROFESIONAL', 35000000), ('ATK', 6000000), ('TI', 25000000), ('KOMUNIKASI', 6000000),
             ('PERJALANAN', 4000000), ('IZIN', 8000000)):
    if v: add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 60000000)
add('L1.12.PROVISI_BEBAN', '', '2027-01', 25000000); add('L1.12.PROVISI_PAKAI', '', '2027-03', 10000000)   # provisi tuntutan pasien
add('L1.15.LAIN_LAIN', '', '2027-02', 4000000)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 2500000)
# beban penjualan: fee TPA asuransi (komisi kanal), promosi, listing paket MCU pasien umum; tanpa ongkos kirim
add('L1.8.KOMISI_PCT', ix(c=ASR), '*', 0.02)
add('L1.8.PROMOSI_DASAR', '', '*', 45000000)
add('L1.8.LISTING', ix(c=UMM), '2027-03', 12000000)
for c, ck, dso in ((BPJS, 0.01, 35), (ASR, 0.01, 40), (PRS, 0.02, 45), (UMM, 0.005, 2)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 0)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0)
add('L1.14.DPO_BAHAN', '', '*', 35); add('L1.14.DPO_LAIN', '', '*', 25)
# register aset tetap
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'gedung rumah sakit': ('PABRIK', 360, None, '2016-01', 110000000000, 40333333333),
    'alat medis dan instalasi gedung': ('PABRIK', 96, 2000000000, '2022-01', 36000000000, 21000000000),
    'CT scan baru': ('PABRIK', 96, None, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 60000000, '2023-01', 480000000, 210000000),
    'peralatan kantor': ('UMUM', 48, None, '2024-07', 600000000, 375000000)}
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='CT scan baru'), '2027-01', 3000000000); add('L1.11.CAPEX', ix(a='CT scan baru'), '2027-02', 5000000000)
add('L1.11.BULAN_SIAP', ix(a='CT scan baru'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 260000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 240000000)              # premi asuransi gedung dan malpraktik setahun
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l='genset sewa'), t, 25000000)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.1), ('rekening koran', 'REVOLVER', 0.12)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 600000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 6000000000); add('L1.12.KAS_MIN', '', '*', 2000000000)
for t, v in zip(T, (450000000, 450000000, 450000000)): add('L1.13.PPH25', '', t, v); add('L1.13.KOREKSI', '', t, 15000000)
for t, v in zip(T, (30000000, 32000000, 31000000)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 300000000)
add('L1.13.DIVIDEN', '', '2027-03', 2500000000)

# ================= engine E5 (rawat inap): hanya sel yang TIDAK diisi lapis khusus
for t in TK: add(E5 + 'BASIS_UPAH', ix(t=t), '*', BASIS[t])
for t, l in ((STD, 9), (MNG, 14), (UTM, 22), (ICU, 18)): add(E5 + 'LUAS_UNIT', ix(t=t), '*', l)
for t, j in ((STD, 6), (MNG, 8), (UTM, 10), (ICU, 24)): add(E5 + 'JAM_ALAT_UNIT', ix(t=t), '*', j)   # jam monitor, pompa infus, dan AC per hari rawat
add(E5 + 'JAM_ORANG_HARI', '', '*', 8); add(E5 + 'HC_HARIAN', '', '*', 6)
add(E5 + 'RESEP_LAYANAN', ix(q=TKP, m=BMB), '*', 0.5)              # BMHP per tindakan keperawatan
add(E5 + 'ENERGI_UNIT_Q', ix(q=TKP, j=LST), '*', 0.3)
add(E5 + 'HARI_BELUM_TAGIH', ix(c=BPJS), '*', 6); add(E5 + 'HARI_BELUM_TAGIH', ix(c=ASR), '*', 3); add(E5 + 'HARI_BELUM_TAGIH', ix(c=PRS), '*', 3)
addb(E5 + 'DEPOSIT_TERIMA', ix(c=UMM), (180000000, 130000000, 210000000))   # deposit rawat inap pasien umum
addb(E5 + 'DEPOSIT_KEMBALI', ix(c=UMM), (170000000, 140000000, 190000000))
add(E5 + 'TERIMA_MUKA', ix(c=PRS), '2027-01', 120000000); add(E5 + 'MASA_MUKA', ix(c=PRS), '*', 6)   # paket rawat inap karyawan dibayar di muka
addb(E5 + 'BEBAN_JUAL_LAIN', ix(c=ASR), (6000000, 5000000, 7000000))      # biaya administrasi klaim asuransi
POOL5 = {'LISTRIK': 55000000, 'PEML_ALAT': 30000000, 'MUTU': 15000000}       # sisanya diisi lapis khusus
for g, v in POOL5.items(): add(E5 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 900, 'AIR': 6000, 'PEML_ALAT': 300}.items(): add(E5 + f'POOL_{g}_TARIF', '', '*', v)   # listrik dan pemeliharaan per jam alat, air per hari rawat
for g, v in {'SDM tidak langsung': 0.25, 'listrik fasilitas': 0.5, 'air dan utilitas': 0.4, 'pemeliharaan peralatan': 0.3, 'kebersihan dan keamanan': 0.2}.items():
    add(E5 + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ================= engine E8 (layanan): hanya sel yang TIDAK diisi lapis khusus
for r_, hh, lb in ((DOK, 0, 40), (PRW, 4, 300), (ANL, 2, 120)):
    add(E8 + 'JAM_LEMBUR', ix(r=r_), '*', lb)
    if hh: add(E8 + 'HC_HARIAN_R', ix(r=r_), '*', hh)
add(E8 + 'ULANG_PCT', ix(p=LAB), '*', 0.02); add(E8 + 'ULANG_PCT', ix(p=RAD), '*', 0.03)
add(E8 + 'QC_PCT', ix(p=LAB), '*', 0.05); add(E8 + 'QC_PCT', ix(p=OPR), '*', 0.1)        # persiapan dan pemulihan kamar operasi
add(E8 + 'TUNGGU_PCT', ix(p=RJ), '*', 0.08)
addb(E8 + 'VOL_TAK_TAGIH', ix(p=RJ, c=UMM), (60, 50, 70))             # kontrol pasca operasi tanpa tagihan
addb(E8 + 'UM_KONTRAK_TERIMA', ix(c=PRS), (300000000, None, None))    # kontrak pemeriksaan kesehatan karyawan dibayar di muka
add(E8 + 'BIAYA_LAIN', ix(p=OPR), '2027-02', 15000000)                # validasi sterilisasi kamar operasi
POOL8 = {'KENDARAAN': 18000000, 'UTIL_OPS': 35000000, 'ASURANSI_OPS': 25000000, 'PELATIHAN': 12000000, 'PEML_FASILITAS': 15000000}
for g, v in POOL8.items(): add(E8 + f'POOL_{g}_DASAR', '', '*', v)
add(E8 + 'POOL_PEML_ALAT_TARIF', '', '*', 25000); add(E8 + 'POOL_KENDARAAN_TARIF', '', '*', 1500)
addb(E8 + 'POOL_UTIL_OPS_TARIF', '', (18000, 18000, 19000))
for g, v in {'upah tidak langsung': 0.2, 'pemeliharaan dan kalibrasi peralatan': 0.4, 'kendaraan operasional': 0.5, 'utilitas operasi': 0.5}.items():
    add(E8 + 'POOL_VAR_PCT', ix(g=g), '*', v)
for p, l in ((RJ, 900), (LAB, 300), (RAD, 350), (OPR, 600), (FAR, 250)): add(E8 + 'LUAS_JASA', ix(p=p), '*', l)

# ================= lapis khusus OPS-49
add(K3 + 'PORSI_BERSAMA_E5', '', '*', 0.45); add(K3 + 'PORSI_BERSAMA_E8', '', '*', 0.55)
# --- rawat inap
for t, n in ((STD, 80), (MNG, 40), (UTM, 20), (ICU, 10)): add(K3 + 'TEMPAT_TIDUR', ix(t=t), '*', n)
addb(K3 + 'TT_TUTUP', ix(t=MNG), (0, 8, 0))                           # Februari: satu bangsal kelas menengah direnovasi
ADMISI = {(STD, BPJS): (420, 330, 470), (STD, UMM): (60, 45, 66), (STD, PRS): (25, 18, 28),
          (MNG, BPJS): (110, 70, 125), (MNG, ASR): (95, 70, 108), (MNG, PRS): (60, 45, 70), (MNG, UMM): (45, 32, 50),
          (UTM, ASR): (95, 72, 110), (UTM, PRS): (55, 42, 64), (UTM, UMM): (30, 22, 35),
          (ICU, BPJS): (26, 20, 34), (ICU, ASR): (16, 12, 20), (ICU, PRS): (8, 6, 10), (ICU, UMM): (6, 5, 8)}
FAK = {STD: (0.95, 0.9, 0.97), MNG: (0.87, 0.72, 0.9), UTM: (0.86, 0.8, 0.9), ICU: (0.95, 0.9, 1.05)}   # Februari sepi, Maret ruang intensif penuh
for (t, c), vs in ADMISI.items(): addb(K3 + 'ADMISI', ix(t=t, c=c), [round(v * f) for v, f in zip(vs, FAK[t])])
for t, v in ((STD, 4), (MNG, 3.6), (UTM, 3.2), (ICU, 5)): add(K3 + 'ALOS', ix(t=t), '*', v)
TARIF = {STD: {BPJS: 300000, UMM: 380000, PRS: 360000}, MNG: {BPJS: 520000, ASR: 650000, PRS: 620000, UMM: 600000},
         UTM: {ASR: 1250000, PRS: 1200000, UMM: 1150000}, ICU: {BPJS: 1800000, ASR: 2600000, PRS: 2500000, UMM: 2400000}}
for t, d in TARIF.items():
    for c, v in d.items(): add(K3 + 'TARIF_KAMAR', ix(t=t, c=c), '*', v)
for (t, c), v in {(MNG, ASR): 0.05, (UTM, ASR): 0.05, (ICU, ASR): 0.03, (STD, PRS): 0.05, (MNG, PRS): 0.07, (UTM, PRS): 0.07, (ICU, PRS): 0.05}.items():
    add(K3 + 'DISKON_KAMAR', ix(t=t, c=c), '*', v)
for t, v in ((STD, 1050000), (MNG, 1650000), (ICU, 7650000)): add(K3 + 'TARIF_PAKET_KASUS', ix(t=t, c=BPJS), '*', v)   # paket penjamin per kasus
for (t, c), v in {(STD, BPJS): 0.02, (MNG, BPJS): 0.02, (ICU, BPJS): 0.03, (MNG, ASR): 0.01, (UTM, ASR): 0.01, (ICU, ASR): 0.015}.items():
    add(K3 + 'KLAIM_DITOLAK', ix(t=t, c=c), '*', v)
for t, v in ((STD, 1), (MNG, 1), (UTM, 1), (ICU, 2)): add(K3 + 'VISITE_PER_HARI', ix(q=VIS, t=t), '*', v)
for t, v in ((STD, 3), (MNG, 3), (UTM, 3), (ICU, 8)): add(K3 + 'VISITE_PER_HARI', ix(q=TKP, t=t), '*', v)
for c, v in ((BPJS, 110000), (ASR, 180000), (PRS, 170000), (UMM, 160000)): add(K3 + 'TARIF_VISITE', ix(q=VIS, c=c), '*', v)
for c, v in ((BPJS, 35000), (ASR, 60000), (PRS, 55000), (UMM, 50000)): add(K3 + 'TARIF_VISITE', ix(q=TKP, c=c), '*', v)
add(K3 + 'RASIO_JASA_VISITE', ix(q=VIS), '*', 0.6); add(K3 + 'RASIO_JASA_VISITE', ix(q=TKP), '*', 0)
for t, v in ((STD, 2.4), (MNG, 3), (UTM, 3.6), (ICU, 10)): add(K3 + 'JAM_PERAWAT_HARI', ix(t=t), '*', v)
for t, b_, mk in ((STD, 2.5, 3), (MNG, 3, 3), (UTM, 3.5, 3), (ICU, 10, 1)):
    add(K3 + 'BMHP_HARI', ix(t=t, m=BMB), '*', b_); add(K3 + 'BMHP_HARI', ix(t=t, m=MKN), '*', mk)
add(K3 + 'HARGA_BMHP_BANGSAL', ix(m=BMB), '*', 14000); addb(K3 + 'HARGA_BMHP_BANGSAL', ix(m=MKN), (32000, 32000, 33500))
add(K3 + 'HARI_STOK_BANGSAL', ix(m=BMB), '*', 20); add(K3 + 'HARI_STOK_BANGSAL', ix(m=MKN), '*', 3)
for t, l, g in ((STD, 10, 0.3), (MNG, 16, 0.3), (UTM, 24, 0.4), (ICU, 55, 5)):
    add(K3 + 'ENERGI_HARI', ix(t=t, j=LST), '*', l); add(K3 + 'ENERGI_HARI', ix(t=t, j=GAS), '*', g)
add(K3 + 'HARGA_ENERGI_RS', ix(j=LST), '*', 1450); add(K3 + 'HARGA_ENERGI_RS', ix(j=GAS), '*', 22000)
add(K3 + 'BOR_NORMAL', '', '*', 0.72)
add(K3 + 'POOL_AIR_RS', '', '*', 35000000); add(K3 + 'POOL_BANGUNAN_RS', '', '*', 40000000)
add(K3 + 'POOL_BERSIH_RS', '', '*', 65000000); add(K3 + 'POOL_ASURANSI_RS', '', '*', 18000000)
# --- layanan (rawat jalan, penunjang, operasi, farmasi)
for r_, po, js, ab in ((DOK, 0.1, 6, 1), (PRW, 0.25, 7, 1.5), (ANL, 0.11, 7, 1)):     # 46% orang langsung; sisanya perawat bangsal rawat inap
    add(K3 + 'PORSI_PERAN', ix(r=r_), '*', po); add(K3 + 'JAM_KERJA_ORANG', ix(r=r_), '*', js); add(K3 + 'HARI_ABSEN_RS', ix(r=r_), '*', ab)
JPL = {(RJ, DOK): 0.12, (RJ, PRW): 0.25, (LAB, ANL): 0.12, (RAD, ANL): 0.4, (RAD, DOK): 0.08, (OPR, DOK): 2.0, (OPR, PRW): 4.5, (FAR, PRW): 0.12}
for (p, r_), v in JPL.items(): add(K3 + 'JAM_PER_LAYANAN', ix(p=p, r=r_), '*', v)
addb(K3 + 'UNIT_ALAT_RS', ix(s=ANZ), (3, 3, 3)); addb(K3 + 'UNIT_ALAT_RS', ix(s=ALR), (2, 2, 3)); add(K3 + 'UNIT_ALAT_RS', ix(s=KOK), '*', 3)   # CT scan siap Maret
for s, j, h in ((ANZ, 20, 0.05), (ALR, 14, 0.08), (KOK, 10, 0.1)):
    add(K3 + 'JAM_ALAT_HARI', ix(s=s), '*', j); add(K3 + 'HENTI_ALAT_RS', ix(s=s), '*', h)
for (p, s), v in {(LAB, ANZ): 0.06, (RAD, ALR): 0.22, (OPR, KOK): 2.0}.items(): add(K3 + 'JAM_ALAT_LAYANAN', ix(p=p, s=s), '*', v)
PERMINTAAN = {(RJ, BPJS): (3800, 3100, 4200), (RJ, ASR): (1300, 1050, 1450), (RJ, PRS): (900, 720, 1000), (RJ, UMM): (1100, 880, 1200),
              (LAB, BPJS): (5200, 4200, 5800), (LAB, ASR): (2200, 1750, 2450), (LAB, PRS): (1600, 1250, 1800), (LAB, UMM): (1300, 1050, 1450),
              (RAD, BPJS): (900, 720, 1050), (RAD, ASR): (420, 330, 480), (RAD, PRS): (260, 210, 300), (RAD, UMM): (220, 180, 250),
              (OPR, BPJS): (130, 100, 165), (OPR, ASR): (70, 55, 82), (OPR, PRS): (38, 30, 45), (OPR, UMM): (25, 20, 30),
              (FAR, BPJS): (4600, 3700, 5100), (FAR, ASR): (1900, 1500, 2100), (FAR, PRS): (1300, 1050, 1450), (FAR, UMM): (1500, 1200, 1650)}
for (p, c), vs in PERMINTAAN.items(): addb(K3 + 'PERMINTAAN_LAYANAN', ix(p=p, c=c), vs)
addb(K3 + 'DITOLAK_LAYANAN', ix(p=OPR, c=BPJS), (0, 0, 22))           # Maret: jadwal kamar operasi penuh, operasi elektif BPJS dirujuk keluar
addb(K3 + 'DITOLAK_LAYANAN', ix(p=RJ, c=BPJS), (0, 0, 150))           # kuota poli harian penuh
TL = {RJ: {BPJS: 190000, ASR: 320000, PRS: 300000, UMM: 280000}, LAB: {BPJS: 95000, ASR: 150000, PRS: 140000, UMM: 135000},
      RAD: {BPJS: 300000, ASR: 450000, PRS: 430000, UMM: 420000}, OPR: {BPJS: 7500000, ASR: 13000000, PRS: 12500000, UMM: 12000000},
      FAR: {BPJS: 140000, ASR: 230000, PRS: 220000, UMM: 200000}}
for p, d in TL.items():
    for c, v in d.items(): add(K3 + 'TARIF_LAYANAN_RS', ix(p=p, c=c), '*', v)
for p in P8:
    add(K3 + 'DISKON_LAYANAN', ix(p=p, c=ASR), '*', 0.05); add(K3 + 'DISKON_LAYANAN', ix(p=p, c=PRS), '*', 0.08)
for p, v in ((RJ, 170000), (LAB, 90000), (RAD, 280000), (OPR, 6600000), (FAR, 135000)): add(K3 + 'TARIF_PAKET_LAYANAN', ix(p=p, c=BPJS), '*', v)
for (p, c), v in {(RJ, BPJS): 0.02, (OPR, BPJS): 0.03, (FAR, BPJS): 0.02, (OPR, ASR): 0.015, (RAD, ASR): 0.01}.items():
    add(K3 + 'KLAIM_DITOLAK_LAYANAN', ix(p=p, c=c), '*', v)
for c, v in ((BPJS, 20), (ASR, 8), (PRS, 5), (UMM, 0)): add(K3 + 'HARI_BELUM_KLAIM', ix(c=c), '*', v)
for (p, m), v in {(LAB, RGN): 1, (FAR, OBT): 1, (OPR, BOK): 1, (OPR, IMP): 0.15, (RAD, BOK): 0.02}.items(): add(K3 + 'PAKAI_LAYANAN_STD', ix(p=p, m=m), '*', v)
for m, v in ((RGN, 0.03), (OBT, 0.015), (BOK, 0.01), (IMP, 0)): add(K3 + 'SUSUT_ED', ix(m=m), '*', v)
add(K3 + 'HARGA_OBAT_BMHP', ix(m=RGN), '*', 32000); addb(K3 + 'HARGA_OBAT_BMHP', ix(m=OBT), (78000, 78000, 81000))
add(K3 + 'HARGA_OBAT_BMHP', ix(m=BOK), '*', 1100000); add(K3 + 'HARGA_OBAT_BMHP', ix(m=IMP), '*', 14000000)
for m, v in ((RGN, 30), (OBT, 25), (BOK, 20), (IMP, 45)): add(K3 + 'HARI_STOK_OBAT', ix(m=m), '*', v)
for p, v in ((RJ, 0.35), (LAB, 0.05), (RAD, 0.12), (OPR, 0.3), (FAR, 0)): add(K3 + 'RASIO_JASA_MEDIS', ix(p=p), '*', v)
add(K3 + 'UTIL_NORMAL_RS', '', '*', 0.8)
add(K3 + 'POOL_ALAT_MEDIS', '', '*', 60000000); add(K3 + 'POOL_LISENSI_RS', '', '*', 22000000)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 7500000000)
for c, p_, ck in ((BPJS, 5200000000, 52000000), (ASR, 2600000000, 26000000), (PRS, 1900000000, 38000000), (UMM, 60000000, 300000)):
    sa('L1.14.PIUTANG', ix(c=c), p_); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
for m, u, h in ((BMB, 6000, 14000), (MKN, 1100, 32000)): sa(E5 + 'STOK_UNIT', ix(m=m), u); sa(E5 + 'SALDO_BAHAN', ix(m=m), u * h)
for c, ak, mk, dp in ((BPJS, 280000000, 0, 0), (ASR, 95000000, 0, 0), (PRS, 70000000, 40000000, 0), (UMM, 0, 0, 160000000)):
    sa(E5 + 'ASET_KONTRAK', ix(c=c), ak); sa(E5 + 'SALDO_MUKA', ix(c=c), mk); sa(E5 + 'SALDO_DEPOSIT', ix(c=c), dp); sa(E5 + 'SALDO_PUNGUT', ix(c=c), 0)
for m, u, h in ((RGN, 10000, 32000), (OBT, 7500, 78000), (BOK, 170, 1100000), (IMP, 50, 14000000)): sa(E8 + 'STOK_UNIT', ix(m=m), u); sa(E8 + 'SALDO_BAHAN', ix(m=m), u * h)
for c, ab, mk in ((BPJS, 1600000000, 0), (ASR, 450000000, 0), (PRS, 250000000, 100000000), (UMM, 0, 0)):
    sa(E8 + 'ASET_BELUM_TAGIH', ix(c=c), ab); sa(E8 + 'PDPT_MUKA', ix(c=c), mk)
sa(E8 + 'UM_DINAS', '', 0); sa(E8 + 'SALDO_PENGEMBANGAN', '', 0)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 42000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l='genset sewa'), 0); sa('L1.12.LIAB_SEWA', ix(l='genset sewa'), 0)
sa('L1.12.PREPAID_SALDO', '', 40000000); sa('L1.12.AKRUAL', '', 380000000); sa('L1.12.PROVISI', '', 60000000)
sa('L1.14.UTANG_BAHAN', '', 1100000000); sa('L1.14.UTANG_LAIN', '', 650000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 2400000000)
sa('L1.13.SALDO_PPN', '', 0); sa('L1.13.UTANG_PPH', '', 420000000); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 28000000)
sa('L1.13.MODAL', '', 50000000000); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E5 + 'SALDO_BAHAN': 'PERS_BAHAN', E5 + 'ASET_KONTRAK': 'K5_ASET_KONTRAK',
         E5 + 'SALDO_MUKA': 'UM_JUAL', E5 + 'SALDO_DEPOSIT': 'K5_JAMINAN', E5 + 'SALDO_PUNGUT': 'K5_UTANG_PUNGUT',
         E8 + 'SALDO_BAHAN': 'K8_PERS_HABIS', E8 + 'ASET_BELUM_TAGIH': 'K8_ASET_KONTRAK', E8 + 'PDPT_MUKA': 'K8_LIAB_MUKA', E8 + 'UM_DINAS': 'K8_UM_DINAS',
         E8 + 'SALDO_PENGEMBANGAN': 'K18_ASET_PENGEMBANGAN',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
         'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'K5_JAMINAN', 'K5_UTANG_PUNGUT', 'K8_LIAB_MUKA',
          'UTANG_GAJI', 'UTANG_BPJS', 'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA'}
TB = {}
for id_, idx, v in SA:
    if id_ in (E5 + 'STOK_UNIT', E8 + 'STOK_UNIT'): continue
    a = mapsa[id_]; TB[a] = TB.get(a, F(0)) + (-F(v) if a in KREDIT else F(v))
laba = sum(TB.values())                             # saldo laba pembuka = penyeimbang (kredit)
assert laba > 0, laba
sa('L1.13.SALDO_LABA', '', laba); TB['SALDO_LABA'] = -laba
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
TB0 = [(a, v) for a, v in TB.items() if v != 0]
assert sum(v for _, v in TB0) == 0
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ---------------------------------------------------------------- pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
reg = {}
for f in os.listdir(OUT + '/paket'):
    if f.startswith('registry'): reg.update({r['id']: r for r in rd(OUT + '/paket/' + f)})
diisi_l3 = {}                                       # sel engine -> anggota tetap pada selektor masuk_ke (kosong = semua sel)
for r in reg.values():
    if r['lapis'] == '3' and r['masuk_ke'] and r['tipe'] != 'DIMENSI':
        tuju, _, sel = r['masuk_ke'].partition('[')
        diisi_l3.setdefault(tuju, []).append({kv.split('=')[0]: kv.split('=')[1] for kv in sel.rstrip(']').split(',') if '=' in kv})
lingkup = lambda i: i.split('.')[1] if i.startswith('L2.E') else ('L1' if i.startswith('L1.') else None)
angset = {(a[0], a[1], a[2]) for a in ang}
l3eng = {}                                          # huruf baris L3 -> engine (masuk_ke), untuk cek anggota per lingkup
for i, r in reg.items():
    if r['lapis'] == '3' and r['masuk_ke']: l3eng[i] = r['masuk_ke'].split('.')[1]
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
        else: assert any((d, x, a) in angset for x in ('E5', 'E8', 'L1')), (id_, kv)
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS)
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for id_, idx, _ in SA: assert id_ in ps, id_
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
