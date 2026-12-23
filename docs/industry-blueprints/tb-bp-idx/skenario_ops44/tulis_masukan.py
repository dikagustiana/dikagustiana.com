# Menulis masukan REKAAN OPS-44 (kontraktor jasa pertambangan, DUA ENGINE), tiga bulan BP Jan-Mar 2027.
#   engine E7 (proyek dan kontrak): tiga kontrak dengan dua kelas pemilik tambang. Pendapatan menurut persentase penyelesaian (biaya),
#     nilai kontrak = volume kontrak x tarif efektif (tarif dasar + eskalasi solar), mobilisasi ditagih sebagai item, termin, uang muka,
#     retensi, pekerjaan tambah, sewa alat pihak ketiga, amortisasi mobilisasi dan demobilisasi.
#   engine E6 (armada dan trip): armada alat sendiri (excavator, dump truck, alat bantu) mengerjakan tiga jenis pekerjaan; satuan layanan =
#     jam operasi. Bahan bakar, ban, pelumas, servis, awak, perbaikan kerusakan, pool armada, penyusutan armada. Tanpa pendapatan sendiri.
# Aliran antar-engine:
#   (1) volume kontrak yang dikerjakan alat sendiri (E7: volume x kurva x (1 - porsi sewa alat) + pekerjaan tambah) = volume kerja armada
#       per jenis pekerjaan (L3 VOL_BCM, ditulis dari angka kontrak di bawah);
#   (2) beban pokok armada dibagi ke kontrak menurut nilai terpasang RAP (L3 BIAYA_ARMADA_E7 -> L2.E7.BIAYA_ENGINE_LAIN) untuk biaya kumulatif
#       dan EAC (persentase penyelesaian), bebannya tetap di engine armada;
#   (3) biaya bersama lapis umum (SDM langsung, SDM tidak langsung, staf, penyusutan bertujuan PABRIK) dibagi 85% armada, 15% kontrak;
#   (4) kanal lapis umum = dua kelas pemilik tambang (piutang, CKPN, PPN). Tidak ada penjualan internal (porsi internal kosong).
# Lapis umum berangkat dari masukan OPS-46 (disalin; anggota dinamai ulang; SDM, aset, pinjaman, pajak ditulis ulang).
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re
from fractions import Fraction as F

ASAL = '/home/claude/backtest/OPS-46/masukan'
OUT = '/home/claude/backtest/OPS-44'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K, E6, E7 = 'L3.OPS44.', 'L2.E6.', 'L2.E7.'

# ------------------------------------------------------------------ anggota
R1, R2, R3 = R = ['kontrak pengupasan dan penambangan', 'kontrak hauling', 'kontrak sewa alat']
OB, CG, HL, MOB = I = ['pengupasan overburden', 'coal getting', 'hauling batubara', 'mobilisasi']
SW, BU = C7 = ['pemilik tambang swasta', 'pemilik tambang badan usaha']
EX, DT, AB = V = ['excavator', 'dump truck', 'alat bantu']
KUP, KCG, KHL = C6 = ['pengupasan', 'coal getting', 'hauling']
SOL, BAN, OLI = M6 = ['solar', 'ban', 'pelumas']
KEL = {SOL: 'BBM', BAN: 'PERAWATAN', OLI: 'PERAWATAN'}
G6 = ['sdm tidak langsung', 'staf armada', 'penyusutan armada', 'asuransi armada', 'izin dan uji berkala', 'pemeliharaan pool', 'telematika',
      'utilitas pool', 'rumah tangga pool']                                     # urutan SUSUN_g E6
G7 = ['sdm tidak langsung lapangan', 'staf proyek', 'penyusutan lapangan', 'kantor lapangan', 'utilitas lapangan', 'pemeliharaan alat',
      'keselamatan kerja', 'asuransi konstruksi', 'pengamanan lokasi', 'survei dan uji mutu']                     # urutan SUSUN_g E7
S7 = ['regu survei', 'regu pengawas lapangan']                                  # sumber daya kontrak (lihat catatan E7 di bawah)
M7 = ['patok dan perlengkapan survei']
PEKERJAAN = {OB: KUP, CG: KCG, HL: KHL}                                         # item kontrak -> jenis pekerjaan armada
GANTI = {'alat berat lama': 'armada alat berat', 'perancah baja': 'bengkel dan workshop', 'alat angkat baru': 'peralatan bengkel baru',
         'kendaraan operasional lapangan': 'kendaraan sarana lapangan', 'gudang dan base camp': 'mess dan base camp'}

# ================================================================== ENGINE E7: kontrak
PEMILIK = {R1: SW, R2: BU, R3: BU}
VOL_KONTRAK = {(R1, OB): 10000000, (R1, CG): 2000000, (R2, HL): 1500000, (R2, MOB): 1, (R3, OB): 900000}
TARIF_DASAR = {(R1, OB): 28000, (R1, CG): 9500, (R2, HL): 39000, (R2, MOB): 2500000000, (R3, OB): 29000}
PORSI_BBM = {OB: .3, CG: .25, HL: .35}                                           # mobilisasi tanpa eskalasi
INDEKS_SOLAR = [1.04, 1.04, 1.08]
RAP_BIAYA = {(R1, OB): 21000, (R1, CG): 6300, (R2, HL): 31000, (R3, OB): 10500}  # biaya armada sendiri rencana per satuan volume kontrak
SUBKON = {(R1, CG): (.1, 9000), (R3, OB): (.5, 24000)}                           # porsi dengan alat sewa pihak ketiga, tarif sewa per satuan
RAP_OVH = {R1: 7200000000, R2: 2700000000, R3: 450000000}
BULAN_TTD = {R1: '2026-04', R2: '2027-01', R3: '2026-10'}
BULAN_SERAH = {R1: '2028-04', R2: '2028-07', R3: '2027-03'}
# porsi volume dikerjakan per bulan (Februari hujan)
KURVA = {(R1, OB): [.04, .03, .044], (R1, CG): [.042, .032, .046], (R2, HL): [.035, .03, .045], (R2, MOB): [1, 0, 0], (R3, OB): [.07, .05, .06]}
KURVA0 = {(R1, OB): .36, (R1, CG): .37, (R3, OB): .82}
TERMIN = {R1: [.036, .036, .03], R2: [.04, .028, .042], R3: [.07, .05, .065]}
RETENSI = {R1: .05, R2: .05, R3: .05}
UM_PCT = {R1: .05, R2: .1}
VOL_KLAIM = {(R1, OB, '2027-02'): 30000}; VO_SAH = {R1: .7}
BIAYA_MOBIL = {R1: 3000000000, R2: 1800000000, R3: 600000000}                   # biaya mobilisasi kontrak (total, '*')
BIAYA_DEMOB = {R3: 350000000}
GARANSI = {R3: .005}
OVERRUN = {R1: .02}
TENDER = {SW: dict(DITAWAR=[0, 180e9, 0], DILEWATI=[60e9, 0, 0], WIN=.3, TELAAH=.0002, AWAL=.001),
          BU: dict(DITAWAR=[90e9, 0, 120e9], DILEWATI=[0, 0, 40e9], WIN=.25, TELAAH=.0002, AWAL=.001)}
# Sumber daya, pool, dan upah kontrak: catatan L3.OPS44.ALIRAN menyuruh dikosongkan. Porsi biaya bersama kontrak (L3 PORSI_BERSAMA_E7)
# dihitung dengan basis jam orang tenaga lapangan kontrak (catatan barisnya), jadi kontrak butuh jam orang dan kapasitas: diisi regu survei
# dan pengawas lapangan (bukan armada, tidak terhitung ganda). Lihat CATATAN-PAKET.
UNIT_SD = {S7[0]: 3, S7[1]: 4}; SHIFT7 = {S7[0]: 1, S7[1]: 2}; JAM_SHIFT7 = {S7[0]: 8, S7[1]: 8}
JAM_SD = {(OB, S7[0]): .0008, (CG, S7[0]): .0008, (HL, S7[0]): .0004, (OB, S7[1]): .0016, (CG, S7[1]): .0014, (HL, S7[1]): .001}
JAM_ORANG = {OB: .004, CG: .004, HL: .002}
JAM_HARI_ORANG7 = 8
POOL7_DASAR = {'KANTOR_LAP': 90000000, 'KESELAMATAN': 60000000, 'PENGAMANAN': 45000000, 'UJI_MUTU': 25000000}
POOL7_TARIF = {'UJI_MUTU': .0004}
POOL7_VAR = {G7[0]: .2, G7[9]: .5}
KAP_NORMAL7 = .7
LUAS7 = {R1: 1200, R2: 300, R3: 200}

# ================================================================== ENGINE E6: armada
UNIT0 = {EX: 6, DT: 36, AB: 6}
UNIT_MASUK = {(DT, '2027-02'): 4}                     # dump truck baru dibeli Februari, beroperasi Maret
UNIT_KELUAR = {(AB, '2027-03'): 1}                    # satu alat bantu tua dihapus Maret
HARGA_UNIT = {DT: 2400000000}; UMUR_UNIT = {DT: 60}
HARI_BREAKDOWN = {EX: [2, 2.5, 1.5], DT: [2, 3, 2], AB: [3, 3, 2.5]}
HARI_LIBUR_KERJA = {EX: 4, DT: 4, AB: 3}
JAM_HARI = {EX: 20, DT: 20, AB: 20}
UT_FLEET = {EX: .75, DT: .7, AB: .55}
OPERATOR = {EX: 2.5, DT: 2.2, AB: 2}
PRODUKTIVITAS = {(EX, KUP): 280, (EX, KCG): 200, (DT, KUP): 45, (DT, KHL): 26, (AB, KUP): 600}
KELAS_KERJA = {KUP: [EX, DT, AB], KCG: [EX], KHL: [DT]}  # kelas yang mengerjakan tiap jenis pekerjaan (volume yang sama per kelas)
LITER_JAM = {EX: 62, DT: 30, AB: 26}
HARGA_SOLAR = [13500, 13500, 14200]
BAN_JAM = {DT: .0015, AB: .0004}; HARGA_BAN = 18000000
OLI_JAM = {EX: .25, DT: .12, AB: .15}; HARGA_OLI = 45000
BIAYA_WO = {EX: 45000000, DT: 12000000, AB: 20000000}; JAM_SERVIS = {EX: 250, DT: 250, AB: 250}
BIAYA_BREAKDOWN = {(DT, '2027-02'): 160000000, (EX, '2027-03'): 220000000}; KLAIM_RUSAK = {DT: .6, EX: .5}
PREMI = {EX: 15000, DT: 8000, AB: 9000}                # premi operator per jam operasi (semua jenis pekerjaan)
HC_HARIAN6 = 12
JAM_ORANG_HARIAN6 = {(DT, KHL): .1}                    # helper harian pengatur lalu lintas hauling, jam per jam operasi
PREMI_ASURANSI = {EX: 60000000, DT: 18000000, AB: 30000000}
POOL6_DASAR = {'IZIN': 30000000, 'BENGKEL': 60000000, 'TELEMATIKA': 25000000, 'UTILITAS': 20000000, 'RT': 15000000}
POOL6_TARIF = {'BENGKEL': 25000, 'UTILITAS': [8000, 8000, 8500]}   # per unit-hari siap
POOL6_VAR = {G6[0]: .2, G6[5]: .4, G6[7]: .5}
KAP_NORMAL6 = .78
LUAS6 = {EX: 1500, DT: 7000, AB: 1500}
DIO6 = {SOL: 5, BAN: 30, OLI: 20}; SELISIH6 = {SOL: .02}
PORSI_BERSAMA6, PORSI_BERSAMA7 = .85, .15

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap OPS-46
SDM = {'LANGSUNG': (115, 6000000, 1200000), 'TIDAK_LANGSUNG': (30, 7000000, 1000000), 'STAF_PABRIK': (22, 11000000, 1500000),
       'JUAL': (4, 12000000, 2000000), 'UMUM': (14, 12000000, 2500000)}
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'armada alat berat': ('PABRIK', 72, 9500000000, '2023-01', 95000000000, 38000000000),
    'bengkel dan workshop': ('PABRIK', 120, None, '2023-01', 3600000000, 1080000000),
    'peralatan bengkel baru': ('PABRIK', 60, 50000000, None, None, None),
    'kendaraan sarana lapangan': ('PABRIK', 48, 100000000, '2023-07', 1800000000, 1200000000),
    'kendaraan pemasaran': ('JUAL', 96, 48000000, '2023-01', 240000000, 96000000),
    'peralatan kantor': ('UMUM', 36, None, '2025-07', 360000000, 180000000)}
L1_GANTI = ('L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.11.', 'L1.12.CAIR', 'L1.12.ANGSURAN', 'L1.12.PLAFON', 'L1.12.KAS_MIN',
            'L1.12.BAYAR_SEWA', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.13.BAYAR_PPH29', 'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.14.UM_PEMASOK',
            'L1.10.SEWA_KANTOR_DASAR', 'L1.10.PROFESIONAL_DASAR', 'L1.18.BIAYA_BERSAMA', 'L1.8.')
KANAL_L1 = {SW: (.005, 45, 1), BU: (.002, 60, 1)}       # CKPN, DSO, porsi kena PPN

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
PIUTANG0 = {SW: 19000000000, BU: 1400000000}
O = dict(kas=9000000000, prepaid=9000000, akrual=450000000, utang_bahan=4200000000, utang_lain=1100000000, um_pemasok=0, imbalan=1500000000,
         ppn=1600000000, pph=400000000, tangguhan=40000000, provisi=60000000, modal=25000000000, ki=30000000000, rk=0)
STOK6 = {SOL: (90000, 13300), BAN: (30, 17500000), OLI: (2500, 44000)}
KASBON0 = 0
# material kontrak: catatan ALIRAN menyuruh kosong. HARGA_RATA E7 kini dijaga (BP-SKEMA §13, PENJAGA-PEMBAGI no. 29), jadi stok pembuka
# pengganjal 400 x 25 rb dicabut Des 2026: anggota material tetap ada, stok dan saldo nol (lihat CATATAN-PAKET).
STOK7 = {M7[0]: (0, 0)}


# ================================================================== tulis
def num(v):
    v = F(v) if not isinstance(v, F) else v
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')

def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())
def ren(s):
    for a, b in GANTI.items(): s = s.replace('=' + a, '=' + b)
    return s

os.makedirs(MAS, exist_ok=True)
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])

# anggota PER LINGKUP. Kanal lapis umum = kelas pemilik (engine armada tanpa pendapatan, kanalnya jenis pekerjaan).
ang = [['c', 'L1', c, ''] for c in C7]
ang += [['r', 'E7', r, ''] for r in R] + [['i', 'E7', i, ''] for i in I] + [['c', 'E7', c, ''] for c in C7]
ang += [['m', 'E7', m, ''] for m in M7] + [['s', 'E7', s, ''] for s in S7] + [['g', 'E7', g, ''] for g in G7]
ang += [['v', 'E6', v, ''] for v in V] + [['c', 'E6', c, ''] for c in C6] + [['m', 'E6', m, ''] for m in M6] + [['g', 'E6', g, ''] for g in G6]
for r in csv.DictReader(open(ASAL + '/anggota.csv')):
    if r['lingkup'] == 'L1' and r['dimensi'] in 'kudf': ang.append([r['dimensi'], 'L1', r['anggota'], r['atribut']])
for a, (tj, *_) in ASET.items(): ang.append(['a', 'L1', a, f'L1.11.TUJUAN={tj}'])
ang.append(['l', 'L1', 'mess dan base camp', 'L1.12.TUJUAN_SEWA=PABRIK'])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

IS = []
def add(i, x, per, v): IS.append([i, x, per, v if isinstance(v, str) else num(v)])
def addt(i, x, vs):
    if not isinstance(vs, list): vs = [vs] * len(T)
    if len(set(vs)) == 1: add(i, x, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v != 0: add(i, x, t, v)

# ---------- lapis umum
for r in csv.DictReader(open(ASAL + '/isian.csv')):
    if not r['id'].startswith('L1.') or 'c=' in r['indeks'] or r['id'].startswith(L1_GANTI): continue
    add(r['id'], ren(r['indeks']), r['periode'], r['nilai'])
for k_, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k_), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k_), '*', gp); add('L1.9.TUNJANGAN', ix(k=k_), '*', tj)
add('L1.10.SEWA_KANTOR_DASAR', ix(d='keuangan'), '*', 45000000); add('L1.10.PROFESIONAL_DASAR', ix(d='keuangan'), '*', 60000000)
addt('L1.18.BIAYA_BERSAMA', '', 80000000)
add('L1.8.PROMOSI_DASAR', '', '*', 10000000)
for c, (ck, dso, ppn) in KANAL_L1.items():
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)
addt('L1.14.UM_PEMASOK', '', [300000000, 250000000, 350000000])              # deposit solar ke pemasok BBM
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='peralatan bengkel baru'), '2027-01', 750000000); add('L1.11.BULAN_SIAP', ix(a='peralatan bengkel baru'), '*', '2027-02')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan sarana lapangan'), '*', '2027-03')
add('L1.11.HASIL_JUAL', ix(a='kendaraan sarana lapangan'), '2027-03', 650000000)
add('L1.12.BAYAR_SEWA', ix(l='mess dan base camp'), '2027-02', 60000000); add('L1.12.BAYAR_SEWA', ix(l='mess dan base camp'), '2027-03', 60000000)
add('L1.12.CAIR', ix(f='kredit investasi'), '2027-02', 8000000000)            # pembiayaan dump truck baru
addt('L1.12.ANGSURAN', ix(f='kredit investasi'), [1250000000, 1250000000, 1400000000])
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 15000000000); add('L1.12.KAS_MIN', '', '*', 5000000000)
for t, ptg in zip(T, (38000000, 35000000, 30000000)):
    add('L1.13.PPH25', '', t, 280000000); add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, ptg)
add('L1.13.BAYAR_PPH29', '', '2027-03', 150000000)
add('L1.13.DIVIDEN', '', '2027-03', 2500000000)

# ---------- E7 (kontrak): lapis khusus dulu, engine hanya sel tanpa pengisi lapis khusus
add(K + 'PORSI_BERSAMA_E7', '', '*', PORSI_BERSAMA7)
addt(K + 'INDEKS_SOLAR', '', INDEKS_SOLAR)
for i_, v in PORSI_BBM.items(): add(K + 'PORSI_BBM_TARIF', ix(i=i_), '*', v)
for (r, i_), v in VOL_KONTRAK.items():
    add(K + 'VOL_KONTRAK', ix(r=r, i=i_), '*', v); add(K + 'TARIF_DASAR', ix(r=r, i=i_), '*', TARIF_DASAR[r, i_])
    if (r, i_) in RAP_BIAYA: add(K + 'RAP_BIAYA_E7', ix(r=r, i=i_), '*', RAP_BIAYA[r, i_])
for (r, i_), (pc, h) in SUBKON.items():
    add(K + 'PORSI_SUBKON_ALAT', ix(r=r, i=i_), '*', pc); add(K + 'TARIF_SEWA_PER_SATUAN', ix(r=r, i=i_), '*', h)
    add(K + 'RAP_SEWA_ALAT', ix(r=r, i=i_), '*', pc * h)
for (r, i_), vs in KURVA.items(): addt(K + 'PORSI_VOL_BULAN', ix(r=r, i=i_), vs)
for r in R:
    add(K + 'RAP_OVH_LAP', ix(r=r), '*', RAP_OVH[r]); add(K + 'BULAN_TTD', ix(r=r), '*', BULAN_TTD[r])
    add(K + 'BULAN_SERAH_AKHIR', ix(r=r), '*', BULAN_SERAH[r]); addt(K + 'PORSI_TERMIN', ix(r=r), TERMIN[r]); add(K + 'PORSI_RETENSI', ix(r=r), '*', RETENSI[r])
    add(K + 'BIAYA_MOBILISASI', ix(r=r), '*', BIAYA_MOBIL[r])
    add(E7 + 'PEMILIK', ix(r=r), '*', PEMILIK[r])
for r, v in BIAYA_DEMOB.items(): add(K + 'BIAYA_DEMOB', ix(r=r), '*', v)
for (r, i_, t), v in VOL_KLAIM.items(): add(K + 'VOL_KLAIM', ix(r=r, i=i_), t, v)
for r, v in VO_SAH.items(): add(K + 'VO_SAH', ix(r=r), '*', v)
for r, v in UM_PCT.items(): add(E7 + 'UM_PCT', ix(r=r), '*', v)
for r, v in GARANSI.items(): add(E7 + 'GARANSI_PCT', ix(r=r), '*', v)
for r, v in OVERRUN.items(): add(E7 + 'OVERRUN_SISA', ix(r=r), '*', v)
for c, d in TENDER.items():
    addt(E7 + 'NILAI_DITAWAR', ix(c=c), [int(v) for v in d['DITAWAR']]); addt(E7 + 'NILAI_DILEWATI', ix(c=c), [int(v) for v in d['DILEWATI']])
    add(E7 + 'WIN_RATE', ix(c=c), '*', d['WIN']); add(E7 + 'TARIF_TELAAH', ix(c=c), '*', d['TELAAH']); add(E7 + 'TARIF_AWAL', ix(c=c), '*', d['AWAL'])
for s in S7:
    add(E7 + 'UNIT_SD', ix(s=s), '*', UNIT_SD[s]); add(E7 + 'SHIFT', ix(s=s), '*', SHIFT7[s]); add(E7 + 'JAM_SHIFT', ix(s=s), '*', JAM_SHIFT7[s])
for (i_, s), v in JAM_SD.items(): add(E7 + 'JAM_SD_UNIT', ix(i=i_, s=s), '*', v)
for i_, v in JAM_ORANG.items(): add(E7 + 'JAM_ORANG_UNIT', ix(i=i_), '*', v); add(E7 + 'BASIS_UPAH', ix(i=i_), '*', 'BULANAN')
add(E7 + 'BASIS_UPAH', ix(i=MOB), '*', 'BULANAN')
add(E7 + 'JAM_HARI_ORANG', '', '*', JAM_HARI_ORANG7)
for g, v in POOL7_DASAR.items(): add(E7 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL7_TARIF.items(): add(E7 + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL7_VAR.items(): add(E7 + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E7 + 'KAP_NORMAL', '', '*', KAP_NORMAL7)
for r, v in LUAS7.items(): add(E7 + 'LUAS_LOKASI', ix(r=r), '*', v)

# ---------- E6 (armada): volume kerja dari kontrak (aliran 1)
def vol_kontrak(r, i_, t):
    k = T.index(t)
    v = F(VOL_KONTRAK[r, i_]) * F(str(KURVA[r, i_][k])) * (1 - F(str(SUBKON.get((r, i_), (0, 0))[0])))
    return v + sum(F(x) for (rr, ii, tt), x in VOL_KLAIM.items() if (rr, ii, tt) == (r, i_, t))   # pekerjaan tambah dikerjakan alat sendiri
VOL_KERJA = {c: [sum(vol_kontrak(r, i_, t) for (r, i_) in VOL_KONTRAK if PEKERJAAN.get(i_) == c) for t in T] for c in C6}
add(K + 'PORSI_BERSAMA_E6', '', '*', PORSI_BERSAMA6)
for c, vs in VOL_KERJA.items():
    for v in KELAS_KERJA[c]:
        addt(K + 'VOL_BCM', ix(v=v, c=c), vs); add(K + 'PRODUKTIVITAS', ix(v=v, c=c), '*', PRODUKTIVITAS[v, c])
# Kombinasi kelas dan jenis pekerjaan yang tidak dikerjakan dibiarkan kosong: JAM_OP_PLAN kini dijaga (BP-SKEMA §13, PENJAGA-PEMBAGI no. 28).
# Isian pengganjal produktivitas 1 dicabut Des 2026 (lihat CATATAN-PAKET).
for v in V:
    addt(K + 'HARI_BREAKDOWN', ix(v=v), HARI_BREAKDOWN[v]); add(K + 'HARI_LIBUR_KERJA', ix(v=v), '*', HARI_LIBUR_KERJA[v])
    add(K + 'JAM_HARI', ix(v=v), '*', JAM_HARI[v]); add(K + 'UT_FLEET', ix(v=v), '*', UT_FLEET[v]); add(K + 'OPERATOR_UNIT', ix(v=v), '*', OPERATOR[v])
    add(K + 'LITER_JAM', ix(v=v), '*', LITER_JAM[v]); add(K + 'OLI_JAM', ix(v=v), '*', OLI_JAM[v])
    if v in BAN_JAM: add(K + 'BAN_JAM', ix(v=v), '*', BAN_JAM[v])
    add(K + 'BIAYA_WO', ix(v=v), '*', BIAYA_WO[v]); add(K + 'JAM_ANTAR_SERVIS', ix(v=v), '*', JAM_SERVIS[v])
    if v in KLAIM_RUSAK: add(K + 'PORSI_KLAIM_RUSAK', ix(v=v), '*', KLAIM_RUSAK[v])
for m in M6: add(K + 'KELOMPOK_INPUT', ix(m=m), '*', KEL[m])
for (v, t), u in UNIT_MASUK.items(): add(K + 'UNIT_MASUK', ix(v=v), t, u)
for (v, t), u in UNIT_KELUAR.items(): add(K + 'UNIT_KELUAR', ix(v=v), t, u)
for (v, t), x in BIAYA_BREAKDOWN.items(): add(K + 'BIAYA_BREAKDOWN', ix(v=v), t, x)
addt(K + 'HARGA_SOLAR', '', HARGA_SOLAR); add(K + 'HARGA_BAN', '', '*', HARGA_BAN); add(K + 'HARGA_OLI', '', '*', HARGA_OLI)
# engine E6 tanpa pengisi lapis khusus
for v, h in HARGA_UNIT.items(): add(E6 + 'HARGA_UNIT', ix(v=v), '*', h); add(E6 + 'UMUR_UNIT', ix(v=v), '*', UMUR_UNIT[v])
for (v, c), x in JAM_ORANG_HARIAN6.items(): add(E6 + 'JAM_ORANG_LAYANAN', ix(v=v, c=c), '*', x)
for c in C6:
    for v in KELAS_KERJA[c]: add(E6 + 'PREMI_LAYANAN', ix(v=v, c=c), '*', PREMI[v])
add(E6 + 'HC_HARIAN', '', '*', HC_HARIAN6)
for m in M6: add(E6 + 'DIO_INPUT', ix(m=m), '*', DIO6[m])
for m, x in SELISIH6.items(): add(E6 + 'SELISIH_PAKAI', ix(m=m), '*', x)
add(E6 + 'PORSI_ENERGI', ix(m=SOL), '*', 1)
add(E6 + 'HARI_KLAIM', '', '*', 60)
for v, x in PREMI_ASURANSI.items(): add(E6 + 'PREMI_UNIT_TAHUN', ix(v=v), '*', x)
for g, x in POOL6_DASAR.items(): add(E6 + f'POOL_{g}_DASAR', '', '*', x)
for g, x in POOL6_TARIF.items(): addt(E6 + f'POOL_{g}_TARIF', '', x)
for g, x in POOL6_VAR.items(): add(E6 + 'POOL_VAR_PCT', ix(g=g), '*', x)
add(E6 + 'KAP_NORMAL', '', '*', KAP_NORMAL6)
for v, x in LUAS6.items(): add(E6 + 'LUAS_ARMADA', ix(v=v), '*', x)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo_awal dan tb_awal
SA = []
def sa(i, x, v): SA.append([i, x, num(v)])
ckpn = {c: F(PIUTANG0[c]) * F(str(KANAL_L1[c][0])) for c in PIUTANG0}
sa('L1.15.KAS', '', O['kas'])
for c in C7: sa('L1.14.PIUTANG', ix(c=c), PIUTANG0[c]); sa('L1.14.CKPN_SALDO', ix(c=c), ckpn[c]); sa('L1.14.UM_PELANGGAN', ix(c=c), 0)
# armada
for v in V:
    sa(E6 + 'UNIT_AKHIR', ix(v=v), UNIT0[v]); sa(E6 + 'UNIT_KELOLA', ix(v=v), 0); sa(E6 + 'ASET_UNIT_SALDO', ix(v=v), 0); sa(E6 + 'DOCKING_SALDO', ix(v=v), 0)
for m, (q, h) in STOK6.items(): sa(E6 + 'STOK_UNIT', ix(m=m), q); sa(E6 + 'SALDO_BAHAN', ix(m=m), q * h)
sa(E6 + 'KASBON_SALDO', '', KASBON0); sa(E6 + 'PIUTANG_KLAIM', '', 0)
# kontrak berjalan: R1 sekitar 36%, R3 sekitar 82%; R2 belum ada. Persentase penyelesaian pembuka dihitung dengan rumus engine.
def tarif_ef(r, i_): return F(TARIF_DASAR[r, i_]) * (1 + F(str(PORSI_BBM.get(i_, 0))) * (F(str(INDEKS_SOLAR[0])) - 1))
def satuan_rap(r, i_): return F(RAP_BIAYA.get((r, i_), 0)) + F(str(SUBKON.get((r, i_), (0, 0))[0])) * SUBKON.get((r, i_), (0, 0))[1]
E7_0 = {}
for r, lebih in ((R1, F(103, 100)), (R3, F(101, 100))):
    items = [i_ for (rr, i_) in VOL_KONTRAK if rr == r]
    nilai = sum(VOL_KONTRAK[r, i_] * tarif_ef(r, i_) for i_ in items)
    bac = sum(VOL_KONTRAK[r, i_] * satuan_rap(r, i_) for i_ in items)
    ev = sum(VOL_KONTRAK[r, i_] * F(str(KURVA0[r, i_])) * satuan_rap(r, i_) for i_ in items)
    biaya = F(round(ev * lebih))
    eac = biaya + (bac - ev) * (1 + F(str(OVERRUN.get(r, 0)))) + RAP_OVH[r] * (1 - ev / bac)
    pdpt = F(round(nilai * biaya / eac))
    termin = F(round(pdpt * (F(97, 100) if r == R1 else F(99, 100))))
    um = F(round(F(str(UM_PCT.get(r, 0))) * nilai))
    um_saldo = um - F(round(termin * F(str(UM_PCT.get(r, 0)))))
    ret = F(round(termin * F(str(RETENSI[r]))))
    neto = pdpt - termin
    E7_0[r] = dict(VO_SAH_KUM=0, BUKU_PESANAN=F(round(nilai)) - pdpt, EV_KUM=F(round(ev)), BIAYA_KUM=biaya, PDPT_KUM=pdpt, TERMIN_KUM=termin, UM_SALDO=um_saldo,
                   RETENSI_SALDO=ret, NETO_KONTRAK=neto, ASET_KONTRAK=max(neto, 0), LIAB_KONTRAK=max(-neto, 0),
                   PROVISI_PEML=F(round(pdpt * F(str(GARANSI.get(r, 0))))), RUGI_KONTRAK_SALDO=0)
NOL7 = {k_: 0 for k_ in E7_0[R1]}
for r in R:
    for k_, v in E7_0.get(r, NOL7).items(): sa(E7 + k_, ix(r=r), v)
    sa(K + 'MOBIL_SISA', ix(r=r), 0)
for r in R:
    for i_ in I:
        sa(E7 + 'KURVA_S_KUM', ix(r=r, i=i_), KURVA0.get((r, i_), 0)); sa(E7 + 'VOL_VO_KUM', ix(r=r, i=i_), 0)
for m in M7: sa(E7 + 'STOK_UNIT', ix(m=m), STOK7[m][0]); sa(E7 + 'SALDO_MATERIAL', ix(m=m), STOK7[m][0] * STOK7[m][1]); sa(E7 + 'CAD_USANG_BAHAN', ix(m=m), 0)
sa(E7 + 'SALDO_PENGEMBANGAN', '', 0)
harga = {a: F(d[4] or 0) for a, d in ASET.items()}; akum = {a: F(d[5] or 0) for a, d in ASET.items()}
for a in ASET: sa('L1.11.HARGA', ix(a=a), harga[a]); sa('L1.11.AKUM', ix(a=a), akum[a]); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), O['ki']); sa('L1.12.PINJAMAN', ix(f='rekening koran'), O['rk'])
sa('L1.12.ROU', ix(l='mess dan base camp'), 0); sa('L1.12.LIAB_SEWA', ix(l='mess dan base camp'), 0)
sa('L1.12.PREPAID_SALDO', '', O['prepaid']); sa('L1.12.AKRUAL', '', O['akrual']); sa('L1.12.PROVISI', '', O['provisi'])
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan']); sa('L1.14.UTANG_LAIN', '', O['utang_lain']); sa('L1.14.UM_PEMASOK', '', O['um_pemasok'])
KK = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
gaji = {}
for k_, (hc, gp, tj) in SDM.items():
    du = hc * (gp + tj)
    gaji[k_] = (round(du * F(5, 31)), round(du * F(11, 100) * F(10, 31)), round(du * F(9, 12)), round(du * F(1, 4)))
    for nm, v in zip(('UTANG_GAJI', 'UTANG_BPJS', 'UTANG_THR', 'UTANG_BONUS'), gaji[k_]): sa('L1.9.' + nm, ix(k=k_), v)
sa('L1.9.LIAB_IMBALAN', '', O['imbalan']); sa('L1.13.SALDO_PPN', '', O['ppn']); sa('L1.13.UTANG_PPH', '', O['pph'])
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', O['tangguhan']); sa('L1.13.MODAL', '', O['modal']); sa('L1.13.AKUM_OCI', '', 0)
jml = lambda d: sum(F(q) * F(h) for q, h in d.values())
s7 = lambda k_: sum(e[k_] for e in E7_0.values())
TB0 = [('KAS', O['kas']), ('PIUTANG', sum(PIUTANG0.values())), ('CKPN', -sum(ckpn.values())), ('UM_BELI', O['um_pemasok']), ('PREPAID', O['prepaid']),
       ('ARM_PERS_OPS', jml(STOK6)), ('PERS_MATERIAL', jml(STOK7)), ('ARM_UM_OPS', KASBON0),
       ('ASET_KONTRAK', s7('ASET_KONTRAK')), ('PIUTANG_RETENSI', s7('RETENSI_SALDO')),
       ('ASET_TETAP', sum(harga.values())), ('AKUM', -sum(akum.values())), ('ASET_PAJAK_TANGGUHAN', O['tangguhan']),
       ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('AKRUAL', -O['akrual']),
       ('UTANG_THR', -sum(g[2] for g in gaji.values())), ('UTANG_GAJI', -sum(g[0] for g in gaji.values())), ('UTANG_BPJS', -sum(g[1] for g in gaji.values())),
       ('UTANG_BONUS', -sum(g[3] for g in gaji.values())), ('LIAB_IMBALAN', -O['imbalan']), ('UTANG_PPH', -O['pph']), ('UTANG_PPN', -O['ppn']),
       ('UTANG_BANK', -(O['ki'] + O['rk'])), ('PROVISI', -O['provisi']), ('LIAB_KONTRAK', -s7('LIAB_KONTRAK')), ('UM_KONTRAK', -s7('UM_SALDO')),
       ('PROVISI_PEMELIHARAAN', -s7('PROVISI_PEML')), ('MODAL', -O['modal'])]
TB0 = [(a, v) for a, v in TB0 if v != 0]
laba = sum(F(v) for _, v in TB0)                     # saldo laba ditahan = penyeimbang neraca pembuka
assert laba > 0, float(laba)
TB0.append(('SALDO_LABA', -laba))
sa('L1.13.SALDO_LABA', '', laba)
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ------------------------------------------------------------------ pemeriksaan berkas
assert sum(F(v) for _, v in TB0) == 0
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN',
         'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA', E6 + 'SALDO_BAHAN': 'ARM_PERS_OPS', E6 + 'KASBON_SALDO': 'ARM_UM_OPS',
         E7 + 'SALDO_MATERIAL': 'PERS_MATERIAL', E7 + 'ASET_KONTRAK': 'ASET_KONTRAK', E7 + 'RETENSI_SALDO': 'PIUTANG_RETENSI', E7 + 'LIAB_KONTRAK': 'LIAB_KONTRAK', E7 + 'UM_SALDO': 'UM_KONTRAK',
         E7 + 'PROVISI_PEML': 'PROVISI_PEMELIHARAAN'}
bukan_akun = {E6 + 'UNIT_AKHIR', E6 + 'STOK_UNIT', E7 + 'STOK_UNIT', E7 + 'KURVA_S_KUM', K + 'MOBIL_SISA'} | {E7 + x for x in 'BUKU_PESANAN EV_KUM BIAYA_KUM PDPT_KUM TERMIN_KUM NETO_KONTRAK'.split()}
jmlsa = {}
for i, x, v in SA:
    if i in mapsa: jmlsa[mapsa[i]] = jmlsa.get(mapsa[i], 0) + F(v)
    else: assert F(v) == 0 or i in bukan_akun, i
for a, v in TB0: assert abs(jmlsa.get(a, 0)) == abs(F(v)), (a, jmlsa.get(a), v)
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
for i, x, per, v in IS:
    assert i in di, i
    dims = [d for d in di[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
    assert di[i]['tipe'] == 'ASUMSI' or i.startswith('L1.11.'), (i, di[i]['tipe'])
    assert not i.startswith('L1.17.')
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS), [x for x in IS if sum(1 for y in IS if y[:3] == x[:3]) > 1][:5]
ps = {r['id']: r for r in rd('POS-SALDO.csv')}
for i, x, v in SA:
    dims = [d for d in ps[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
# lapis paling khusus: tidak ada sel engine yang diisi padahal punya pengisi lapis 3
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-OPS-44.csv', encoding='utf-8')))
isi_engine = {(i, x) for i, x, _, _ in IS if i.startswith('L2.E')}
for r in reg:
    if r['tipe'] == 'DIMENSI' or not r['masuk_ke']: continue
    mm = re.match(r'(L2\.E\d+\.\w+)(?:\[(.*)\])?', r['masuk_ke']); tid, sel = mm.group(1), mm.group(2) or ''
    tetap = dict(kv.split('=', 1) for kv in sel.split(',') if '=' in kv)
    for i, x in isi_engine:
        if i != tid: continue
        dx = dict(kv.split('=', 1) for kv in x.split('|') if kv)
        assert not all(dx.get(k_) == v for k_, v in tetap.items()), ('isi di lapis 3', i, x, r['id'])
l3 = [r['id'] for r in reg if r['tipe'] == 'ASUMSI']; terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3 if i in terisi]), 'dari', len(l3), '| tidak diisi:', [i for i in l3 if i not in terisi])
print('volume kerja armada', {c: [float(x) for x in vs] for c, vs in VOL_KERJA.items()})
for r, e in E7_0.items(): print(r, {k_: round(float(v)) for k_, v in e.items() if v})
