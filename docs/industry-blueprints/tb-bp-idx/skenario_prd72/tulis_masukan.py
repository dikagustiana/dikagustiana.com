"""Menulis masukan REKAAN PRD-72 (pengembang properti rekaan, DUA ENGINE), tiga bulan BP Jan-Mar 2027.
  engine E11 (penjualan unit properti): tiga proyek (kluster rumah tapak tahap awal dan lanjutan, kawasan apartemen dan ruko),
            empat tipe unit; bank tanah, tanah dalam pengembangan, real estat; kontraktor bangunan dan prasarana; uang muka
            pembeli, KPR, dana ditahan bank; pengakuan saat serah (rumah tapak) dan sepanjang waktu (apartemen dan ruko).
  engine E5 (penjualan kapasitas per satuan waktu, blok SEWA): ruang sewa ritel dan perkantoran per m2-hari, service charge
            dan parkir, deposit, sewa di muka, sewa garis lurus, insentif fit-out, properti investasi.
Aliran antar-engine: (1) biaya bersama lapis umum (SDM langsung, SDM tidak langsung, staf, penyusutan PABRIK) dibagi
PORSI_E11 65% / PORSI_E5 = 1 - PORSI_E11; (2) penjualan internal: 5% penjualan kelas apartemen dan ruko ke engine sewa
(lantai ruko disewakan), dieliminasi sekali di laporan; (3) kanal (kelas penjualan) lapis umum menjumlah kedua engine.
Lapis umum berangkat dari masukan OPS-40 (seperti OPS-49): baris tanpa kanal disalin, nama aset dan sewa diganti, besaran
SDM, aset, pinjaman, dan pajak ditulis ulang. Anggota ditulis PER LINGKUP (E11, E5, L1). Isian pada lapis paling khusus.
Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/PRD-72'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E5, E11 = 'L3.PRD72.', 'L2.E5.', 'L2.E11.'

# ------------------------------------------------------------------ anggota
R1, R2, R3 = 'kluster rumah tapak tahap awal', 'kluster rumah tapak tahap lanjutan', 'kawasan apartemen dan ruko'
RR = [R1, R2, R3]
Y1, Y2, Y3, Y4 = 'rumah tapak subsidi', 'rumah tapak komersial', 'unit apartemen', 'ruko'
YY = [Y1, Y2, Y3, Y4]
CT, CA, CR, CK = 'penjualan rumah tapak', 'penjualan apartemen dan ruko', 'sewa ritel', 'sewa perkantoran'
C11, C5 = [CT, CA], [CR, CK]
KELAS = {Y1: CT, Y2: CT, Y3: CA, Y4: CA}
TR, TK = 'ruang sewa ritel', 'ruang sewa perkantoran'
TT = [TR, TK]
SC, PKR = 'service charge area bersama', 'parkir'
BHN, LST = 'bahan pemeliharaan gedung', 'listrik area bersama'
G5 = ['SDM tidak langsung', 'staf operasi', 'penyusutan aset operasi', 'listrik fasilitas', 'air dan utilitas', 'pemeliharaan peralatan',
      'pemeliharaan bangunan', 'kebersihan dan keamanan', 'keselamatan dan mutu', 'asuransi operasi']               # urutan SUSUN_g E5
G11 = ['SDM langsung proyek', 'SDM tidak langsung proyek', 'staf proyek', 'penyusutan alat dan fasilitas proyek', 'perizinan dan legalitas',
       'keamanan dan kebersihan lokasi', 'asuransi pekerjaan konstruksi', 'pemeliharaan lokasi dan fasilitas sementara']  # urutan SUSUN_g E11
GANTI = {'bangunan gudang berpendingin': 'kantor proyek dan galeri pemasaran', 'mesin pendingin': 'alat berat proyek',
         'rak dan pendingin baru': 'alat berat baru', 'forklift sewa': 'kendaraan proyek sewa'}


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

# register aset tetap (dipakai juga untuk atribut anggota a)
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'kantor proyek dan galeri pemasaran': ('JUAL', 120, None, '2021-01', 9000000000, 4500000000),
    'alat berat proyek': ('PABRIK', 96, 1500000000, '2022-01', 18000000000, 10312500000),
    'alat berat baru': ('PABRIK', 96, None, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 100000000, '2023-01', 1200000000, 550000000),
    'peralatan kantor': ('UMUM', 48, None, '2024-07', 900000000, 562500000)}

# ---------------------------------------------------------------- periode, anggota (per lingkup)
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['r', 'E11', r, ''] for r in RR] + [['y', 'E11', y, ''] for y in YY] + [['c', 'E11', c, ''] for c in C11] + [['g', 'E11', g, ''] for g in G11]
ang += [['t', 'E5', t, 'L2.E5.BASIS_UPAH=BULANAN'] for t in TT] + [['c', 'E5', c, ''] for c in C5] + [['q', 'E5', q, ''] for q in (SC, PKR)]
ang += [['m', 'E5', BHN, ''], ['j', 'E5', LST, '']] + [['g', 'E5', g, ''] for g in G5]
ang += [['c', 'L1', c, ''] for c in C11 + C5]                 # kelas penjualan bersama di lapis umum (piutang, CKPN, komisi, PPN)
for a in ang40:                                               # dimensi lapis umum dari OPS-40
    if a['lingkup'] != 'L1': continue
    nm = GANTI.get(a['anggota'], a['anggota']); atr = a['atribut']
    if a['dimensi'] == 'a' and nm in ASET: atr = 'L1.11.TUJUAN=' + ASET[nm][0]      # tujuan aset menurut register paket ini
    ang.append([a['dimensi'], a['lingkup'], nm, atr])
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
# SDM: LANGSUNG = pengawas lapangan proyek dan teknisi gedung sewa; tidak langsung = keamanan, kebersihan, administrasi lapangan
SDM = {'LANGSUNG': (80, 7500000, 1000000), 'TIDAK_LANGSUNG': (45, 5500000, 600000), 'STAF_PABRIK': (20, 14000000, 2500000), 'JUAL': (30, 8000000, 2000000),
       'UMUM': (35, 11000000, 2500000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 30000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 30000000)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 20000000)
D = 'd=keuangan dan umum'
for g, v in (('UTIL_KANTOR', 40000000), ('PROFESIONAL', 150000000), ('ATK', 15000000), ('TI', 60000000), ('KOMUNIKASI', 15000000),
             ('PERJALANAN', 20000000), ('IZIN', 30000000)):
    add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 100000000)
add('L1.12.PROVISI_BEBAN', '', '2027-02', 120000000); add('L1.12.PROVISI_PAKAI', '', '2027-03', 40000000)   # provisi sengketa pembeli
add('L1.15.LAIN_LAIN', '', '2027-03', 25000000)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 30000000)
# beban penjualan: komisi agen sewa ritel (komisi penjualan unit dikapitalisasi engine; kanal penjualan unit dikosongkan), promosi, acara pusat belanja
add('L1.8.KOMISI_PCT', ix(c=CR), '*', 0.01)
add('L1.8.PROMOSI_DASAR', '', '*', 300000000)
add('L1.8.LISTING', ix(c=CR), '2027-03', 150000000)
for c, ck, dso, ppn in ((CT, 0.002, 30, 0.6), (CA, 0.002, 30, 1), (CR, 0.01, 20, 1), (CK, 0.01, 25, 1)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.8)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 30)
# register aset tetap
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='alat berat baru'), '2027-01', 2500000000); add('L1.11.CAPEX', ix(a='alat berat baru'), '2027-02', 1500000000)
add('L1.11.BULAN_SIAP', ix(a='alat berat baru'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 700000000)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 600000000)              # premi asuransi kantor dan galeri setahun
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l='kendaraan proyek sewa'), t, 30000000)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.1), ('rekening koran', 'REVOLVER', 0.12)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 2000000000)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 20000000000); add('L1.12.KAS_MIN', '', '*', 10000000000)
for t, v in zip(T, (150000000, 150000000, 150000000)): add('L1.13.PPH25', '', t, v); add('L1.13.KOREKSI', '', t, 40000000)
for t, v in zip(T, (60000000, 62000000, 61000000)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 250000000)

# ================= engine E5 (sewa): hanya sel yang TIDAK diisi lapis khusus
for t in TT: add(E5 + 'BASIS_UPAH', ix(t=t), '*', 'BULANAN')
add(E5 + 'JAM_ORANG_UNIT', ix(t=TR), '*', 0.002); add(E5 + 'JAM_ORANG_UNIT', ix(t=TK), '*', 0.0015)     # jam teknisi per m2-hari
add(E5 + 'JAM_ALAT_UNIT', ix(t=TR), '*', 0.01); add(E5 + 'JAM_ALAT_UNIT', ix(t=TK), '*', 0.008)        # jam lift, eskalator, dan AC per m2-hari
add(E5 + 'JAM_ORANG_HARI', '', '*', 8)
add(E5 + 'RESEP_UNIT', ix(t=TR, m=BHN), '*', 0.001); add(E5 + 'RESEP_UNIT', ix(t=TK, m=BHN), '*', 0.0006)
addb(E5 + 'HARGA_LOKAL', ix(m=BHN), (250000, 250000, 260000)); add(E5 + 'DIO_BAHAN', ix(m=BHN), '*', 20)
add(E5 + 'ENERGI_UNIT', ix(t=TR, j=LST), '*', 0.5); add(E5 + 'ENERGI_UNIT', ix(t=TK, j=LST), '*', 0.35)   # kWh per m2-hari
add(E5 + 'HARGA_ENERGI', ix(j=LST), '*', 1600)
add(E5 + 'HARI_BELUM_TAGIH', ix(c=CR), '*', 3)                    # sewa persentase omzet ditagih sesudah laporan penyewa
add(E5 + 'TARIF_SELISIH', ix(t=TK, c=CK), '*', 300)               # masa bebas sewa perkantoran diakui garis lurus
add(E5 + 'INSENTIF_BAYAR', ix(c=CR), '2027-02', 1200000000); add(E5 + 'MASA_INSENTIF', ix(c=CR), '*', 36)   # kontribusi fit-out penyewa jangkar
addb(E5 + 'BEBAN_JUAL_LAIN', ix(c=CR), (40000000, 35000000, 60000000))   # acara dan dekorasi pusat belanja
for g, v in {'LISTRIK': 20000, 'AIR': 50, 'PEML_ALAT': 5000}.items(): add(E5 + f'POOL_{g}_TARIF', '', '*', v)   # listrik dan pemeliharaan per jam alat, air per m2-hari
for g, v in {'SDM tidak langsung': 0.2, 'listrik fasilitas': 0.5, 'air dan utilitas': 0.4, 'pemeliharaan peralatan': 0.3, 'kebersihan dan keamanan': 0.1}.items():
    add(E5 + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ================= engine E11 (penjualan unit): hanya sel yang TIDAK diisi lapis khusus
for g, v in {'SDM langsung proyek': 0.6, 'keamanan dan kebersihan lokasi': 0.2, 'pemeliharaan lokasi dan fasilitas sementara': 0.3, 'perizinan dan legalitas': 0.5}.items():
    add(E11 + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ================= lapis khusus PRD-72
add(K3 + 'PORSI_E11', '', '*', 0.65)
for y in YY: add(K3 + 'KELAS_TIPE', ix(y=y), '*', KELAS[y])
# --- tanah
add(K3 + 'LUAS_LAHAN_BELI', ix(r=R2), '2027-02', 20000); add(K3 + 'HARGA_LAHAN_M2', ix(r=R2), '*', 900000)
add(K3 + 'BAYAR_UM_LAHAN_L3', ix(r=R2), '2027-01', 5000000000)
add(K3 + 'TARIF_BPHTB', '', '*', 0.05); add(K3 + 'BIAYA_IZIN', ix(r=R2), '2027-02', 500000000)
addb(K3 + 'LAHAN_KE_KEMBANG', ix(r=R2), (8000, 0, 6000))
# --- rencana tapak, harga
UNIT = {(R1, Y1): 240, (R1, Y2): 160, (R2, Y1): 180, (R2, Y2): 200, (R3, Y3): 320, (R3, Y4): 40}
for (r, y), n in UNIT.items(): add(K3 + 'UNIT_PER_TIPE', ix(r=r, y=y), '*', n)
# Pasangan proyek-tipe tanpa unit tidak diisi (kosong = nol). Dulu diisi 1 unit berharga nol karena BIAYA_M2 membagi nol; pengganjal itu
# dicabut Des 2026 sesudah registry memasang penjaga pembagi nol (kerja/PENJAGA-PEMBAGI.md bagian 4 no. 22, BP-SKEMA §13).
LB = {Y1: 36, Y2: 70, Y3: 45, Y4: 120}; LT = {Y1: 72, Y2: 120, Y3: 10, Y4: 80}
for y in YY: add(K3 + 'LUAS_BANGUNAN_TIPE', ix(y=y), '*', LB[y]); add(K3 + 'LUAS_TANAH_TIPE', ix(y=y), '*', LT[y])
HM2 = {(R1, Y1): 4500000, (R1, Y2): 9500000, (R2, Y1): 4500000, (R2, Y2): (10200000, 10200000, 10500000), (R3, Y3): 18000000, (R3, Y4): 15000000}
for (r, y), v in HM2.items(): addb(K3 + 'HARGA_M2', ix(r=r, y=y), v if isinstance(v, tuple) else (v,) * 3)
H = {k: (v if isinstance(v, tuple) else (v,) * 3)[0] * LB[k[1]] for k, v in HM2.items()}     # harga unit Januari
# --- penjualan, PPJB, batal, serah, bangun (unit per bulan)
PESAN = {(R1, Y1): (8, 6, 10), (R1, Y2): (6, 4, 7), (R2, Y1): (10, 7, 12), (R2, Y2): (12, 8, 15), (R3, Y3): (6, 4, 8), (R3, Y4): (1, 1, 2)}
PPJB = {(R1, Y1): (10, 8, 12), (R1, Y2): (6, 5, 8), (R2, Y1): (6, 5, 8), (R2, Y2): (8, 6, 10), (R3, Y3): (5, 4, 7), (R3, Y4): (1, 1, 1)}
BATAL = {(R1, Y1): (1, 0, 1), (R1, Y2): (0, 1, 0), (R2, Y2): (1, 0, 1), (R3, Y3): (1, 0, 0)}
SERAH = {(R1, Y1): (14, 10, 16), (R1, Y2): (8, 6, 9)}
MULAI = {(R1, Y1): (6, 0, 4), (R1, Y2): (4, 0, 4), (R2, Y1): (20, 0, 20), (R2, Y2): (15, 0, 15)}
SELESAI = {(R1, Y1): (10, 8, 12), (R1, Y2): (6, 5, 8)}
for nm, d in (('PESAN_TIPE', PESAN), ('PPJB_TIPE', PPJB), ('BATAL_TIPE', BATAL), ('SERAH_JADWAL', SERAH), ('MULAI_BANGUN', MULAI), ('SELESAI_BANGUN', SELESAI)):
    for (r, y), vs in d.items(): addb(K3 + nm, ix(r=r, y=y), vs)
# --- uang muka pembeli, KPR, komisi, batal, pajak final
TJ = {Y1: 1000000, Y2: 5000000, Y3: 10000000, Y4: 25000000}
DP = {(R1, Y1): 1620000, (R1, Y2): 33250000, (R2, Y1): 1620000, (R2, Y2): 35700000, (R3, Y3): 40000000, (R3, Y4): 90000000}
ANG = {(R1, Y2): 6000000, (R2, Y2): 6000000, (R3, Y3): 8000000, (R3, Y4): 25000000}
for (r, y) in UNIT:
    add(K3 + 'TANDA_JADI_L3', ix(r=r, y=y), '*', TJ[y]); add(K3 + 'DP_PPJB', ix(r=r, y=y), '*', DP[(r, y)])
    if (r, y) in ANG: add(K3 + 'CICILAN_DP', ix(r=r, y=y), '*', ANG[(r, y)])
KPR = {Y1: 0.95, Y2: 0.8, Y3: 0.7, Y4: 0.6}; TAHAN = {Y1: 0.05, Y2: 0.1, Y3: 0.1, Y4: 0.1}
KOM = {Y1: 0.01, Y2: 0.025, Y3: 0.03, Y4: 0.03}; HANGUS = {Y1: 0.1, Y2: 0.3, Y3: 0.3, Y4: 0.3}
FINAL = {Y1: 0.01, Y2: 0.025, Y3: 0.025, Y4: 0.025}; GAR = {Y1: 1500000, Y2: 4000000, Y3: 6000000, Y4: 10000000}
NRV = {Y1: 150000000, Y2: 440000000, Y3: 900000000, Y4: 2000000000}; IUR = {Y1: 100000, Y2: 300000}
for y in YY:
    add(K3 + 'KPR_PORSI', ix(y=y), '*', KPR[y]); add(K3 + 'TAHAN_BANK_PORSI', ix(y=y), '*', TAHAN[y]); add(K3 + 'KOMISI_PCT_L3', ix(y=y), '*', KOM[y])
    add(K3 + 'PORSI_HANGUS', ix(y=y), '*', HANGUS[y]); add(K3 + 'TARIF_FINAL_L3', ix(y=y), '*', FINAL[y]); add(K3 + 'GARANSI_PER_UNIT', ix(y=y), '*', GAR[y])
    add(K3 + 'NRV_PER_UNIT', ix(y=y), '*', NRV[y])
    if y in IUR: add(K3 + 'IURAN_PER_UNIT', ix(y=y), '*', IUR[y])
add(K3 + 'LEPAS_TAHAN_L3', '', '*', 0.15); add(K3 + 'BAYAR_REFUND_L3', '', '*', 0.5); add(K3 + 'PAKAI_GARANSI_L3', '', '*', 0.05)
add(K3 + 'PORSI_INTERNAL_E11', ix(c=CA), '*', 0.05)                # lantai ruko dibeli engine sewa
add(K3 + 'SEPANJANG_L3', ix(r=R3), '*', 1)                          # apartemen dan ruko: hak tagih atas pekerjaan selesai, diakui sepanjang waktu
add(K3 + 'TARIF_DISKONTO_L3', '', '*', 0.08)
add(K3 + 'PORSI_UM_JAUH', ix(r=R2), '*', 0.3); add(K3 + 'PORSI_UM_JAUH', ix(r=R3), '*', 0.5)
# --- kontraktor
NKB = {R1: 60000000000, R2: 120000000000, R3: 160000000000}; NKP = {R1: 25000000000, R2: 30000000000, R3: 20000000000}
PB = {R1: (0.03, 0.02, 0.03), R2: (0.02, 0.01, 0.03), R3: (0.035, 0.03, 0.04)}; PP = {R1: (0.01, 0.01, 0.01), R2: (0.04, 0.02, 0.05), R3: (0, 0, 0)}
for r in RR:
    add(K3 + 'NILAI_KONTRAK_BANGUN', ix(r=r), '*', NKB[r]); addb(K3 + 'PROGRES_BANGUN', ix(r=r), PB[r])
    add(K3 + 'NILAI_KONTRAK_INFRA', ix(r=r), '*', NKP[r]); addb(K3 + 'PROGRES_INFRA', ix(r=r), PP[r])
    add(K3 + 'RETENSI_KONTRAKTOR', ix(r=r), '*', 0.05); add(K3 + 'HARI_BAYAR_KONTRAKTOR', ix(r=r), '*', 30)
add(K3 + 'UM_KONTRAKTOR_BAYAR', ix(r=R2), '2027-01', 3000000000)
add(K3 + 'POTONG_UM_KONTRAKTOR', ix(r=R2), '*', 0.1); add(K3 + 'POTONG_UM_KONTRAKTOR', ix(r=R3), '*', 0.1)
add(K3 + 'LEPAS_RETENSI_L3', '', '*', 0.05)
addb(K3 + 'AKTIF_BANGUN', ix(r=R1), (1, 1, 1)); addb(K3 + 'AKTIF_BANGUN', ix(r=R2), (1, 0.5, 1)); addb(K3 + 'AKTIF_BANGUN', ix(r=R3), (1, 1, 1))
# --- garansi, kawasan, overhead proyek
addb(K3 + 'BEBAN_KAWASAN_L3', ix(r=R1), (180000000, 175000000, 185000000)); addb(K3 + 'BEBAN_KAWASAN_L3', ix(r=R2), (60000000, 60000000, 65000000))
for r, j, a, l in ((R1, (5200, 4800, 5000), (300, 250, 280), (40000, 40000, 38000)), (R2, (6000, 3500, 6500), (900, 400, 1000), (60000, 30000, 65000)),
                   (R3, (7000, 6800, 7200), (600, 600, 650), (15000, 15000, 15000))):
    addb(K3 + 'JAM_TIM_PROYEK', ix(r=r), j); addb(K3 + 'JAM_ALAT_PROYEK', ix(r=r), a); addb(K3 + 'LUAS_LOKASI_AKTIF', ix(r=r), l)
add(K3 + 'LUAS_LOKASI_NORMAL', '', '*', 110000)                    # Februari musim hujan: lokasi tahap lanjutan berhenti sebagian
for k, v in (('PERIZINAN', 150000000), ('KEAMANAN', 250000000), ('ASURANSI_CAR', 120000000), ('PEML_LOKASI', 100000000)):
    add(K3 + f'BIAYA_{k}_DASAR', '', '*', v)
# --- estimasi biaya proyek (RAB): sisa biaya menjaga margin rencana ~28-35%
EST = {R1: F(72, 100) * sum(UNIT[(R1, y)] * H[(R1, y)] for y in (Y1, Y2)), R2: F(70, 100) * sum(UNIT[(R2, y)] * H[(R2, y)] for y in (Y1, Y2)),
       R3: F(65, 100) * sum(UNIT[(R3, y)] * H[(R3, y)] for y in (Y3, Y4))}
KUMB0 = {R1: 96100000000, R2: 29400000000, R3: 143000000000}
LAHAN_KE = {R1: (0, 0, 0), R2: (8000 * 800000, 0, 6000 * 800000), R3: (0, 0, 0)}   # perkiraan nilai tanah dipindah
TAMB = {R1: 70000000, R2: 120000000, R3: 450000000}                   # perkiraan bunga dan overhead per bulan
for r in RR:
    kum = F(KUMB0[r]); sisa = []
    for i in range(3):
        kum += NKB[r] * F(str(PB[r][i])) + NKP[r] * F(str(PP[r][i])) + LAHAN_KE[r][i] + TAMB[r]
        sisa.append(int(round(EST[r] - kum, -6)))
    addb(K3 + 'SISA_BIAYA_L3', ix(r=r), sisa)
# --- sewa (E5)
for t, l, tp in ((TR, 14000, (500, 500, 0)), (TK, 18000, (1200, 1200, 1200))):
    add(K3 + 'LUAS_SEWA', ix(t=t), '*', l); addb(K3 + 'LUAS_TUTUP_SEWA', ix(t=t), tp)
addb(K3 + 'LUAS_TERISI', ix(t=TR, c=CR), (11500, 11000, 12200)); addb(K3 + 'LUAS_TERISI', ix(t=TK, c=CK), (12000, 11800, 12500))
add(K3 + 'TARIF_SEWA_M2', ix(t=TR, c=CR), '*', 260000); add(K3 + 'TARIF_SEWA_M2', ix(t=TK, c=CK), '*', 165000)
add(K3 + 'DISKON_SEWA', ix(t=TR, c=CR), '*', 0.05); add(K3 + 'DISKON_SEWA', ix(t=TK, c=CK), '*', 0.08)
for t in TT: add(K3 + 'INTENSITAS_SC', ix(q=SC, t=t), '*', 1)
add(K3 + 'INTENSITAS_SC', ix(q=PKR, t=TR), '*', 0.03); add(K3 + 'INTENSITAS_SC', ix(q=PKR, t=TK), '*', 0.015)
add(K3 + 'TARIF_SC', ix(q=SC, c=CR), '*', 3000); add(K3 + 'TARIF_SC', ix(q=SC, c=CK), '*', 2700)
for c in C5: add(K3 + 'TARIF_SC', ix(q=PKR, c=c), '*', 5000)
add(K3 + 'SEWA_DITERIMA_MUKA', ix(c=CR), '2027-01', 6000000000); add(K3 + 'MASA_SEWA_MUKA', ix(c=CR), '*', 6)
add(K3 + 'SEWA_DITERIMA_MUKA', ix(c=CK), '2027-03', 3000000000); add(K3 + 'MASA_SEWA_MUKA', ix(c=CK), '*', 3)
addb(K3 + 'DEPOSIT_SEWA_TERIMA', ix(c=CR), (300000000, 150000000, 450000000)); addb(K3 + 'DEPOSIT_SEWA_TERIMA', ix(c=CK), (200000000, 0, 250000000))
addb(K3 + 'DEPOSIT_SEWA_KEMBALI', ix(c=CR), (100000000, 200000000, 0)); addb(K3 + 'DEPOSIT_SEWA_KEMBALI', ix(c=CK), (0, 150000000, 0))
add(K3 + 'DEPOSIT_SEWA_POTONG', ix(c=CR), '2027-02', 40000000)
addb(K3 + 'PEROLEHAN_PROPERTI_SEWA', '', (800000000, 600000000, 900000000))   # renovasi lantai kantor dan lantai ruko yang disewakan
for k, v in (('LISTRIK', 900000000), ('AIR', 150000000), ('PEML_ALAT', 250000000), ('PEML_BANGUNAN', 200000000), ('KEBERSIHAN', 450000000), ('MUTU', 60000000),
             ('ASURANSI', 120000000)):
    add(K3 + f'{k}_SEWA_DASAR', '', '*', v)
add(K3 + 'OKUPANSI_NORMAL_SEWA', '', '*', 0.77)
add(K3 + 'HARI_TUTUP_SEWA', ix(t=TK), '2027-03', 1)                 # satu hari pemeliharaan instalasi gedung kantor
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ---------------------------------------------------------------- saldo awal dan neraca saldo pembuka
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 45000000000)
for c, p_, ck in ((CT, 420000000, 900000), (CA, 0, 0), (CR, 1900000000, 19000000), (CK, 1400000000, 14000000)):
    sa('L1.14.PIUTANG', ix(c=c), p_); sa('L1.14.CKPN_SALDO', ix(c=c), ck)
# --- E5
sa(E5 + 'STOK_UNIT', ix(m=BHN), 250); sa(E5 + 'SALDO_BAHAN', ix(m=BHN), 250 * 250000)
for c, ak, mk, dp, gl in ((CR, 270000000, 2000000000, 8500000000, 0), (CK, 0, 600000000, 5500000000, 1500000000)):
    sa(E5 + 'ASET_KONTRAK', ix(c=c), ak); sa(E5 + 'SALDO_MUKA', ix(c=c), mk); sa(E5 + 'SALDO_DEPOSIT', ix(c=c), dp); sa(E5 + 'SALDO_PUNGUT', ix(c=c), 0)
    sa(E5 + 'SALDO_SEWA_GL', ix(c=c), gl); sa(E5 + 'SALDO_INSENTIF', ix(c=c), 0)
sa(E5 + 'SALDO_PROPERTI', '', 380000000000)
# --- E11: posisi unit 31 Des 2026
KJ0 = {(R1, Y1): 200, (R1, Y2): 120, (R2, Y1): 40, (R2, Y2): 60, (R3, Y3): 200, (R3, Y4): 24}
KS0 = {(R1, Y1): 150, (R1, Y2): 85}
SPJ0 = {(R1, Y1): 40, (R1, Y2): 30, (R2, Y1): 10, (R2, Y2): 25, (R3, Y3): 180, (R3, Y4): 22}
SB0 = {(R1, Y1): 30, (R1, Y2): 30, (R2, Y2): 20, (R3, Y3): 320, (R3, Y4): 40}
SS0 = {(R1, Y1): 40, (R1, Y2): 40}
UM0 = {(R1, Y1): 114800000, (R1, Y2): 3325000000, (R2, Y1): 56200000, (R2, Y2): 1642500000, (R3, Y3): 40500000000, (R3, Y4): 12960000000}
AK0 = {(R2, Y2): 15000000, (R3, Y3): 1200000000, (R3, Y4): 350000000}
TS0 = {(R1, Y1): 70000000, (R1, Y2): 294000000}
KT0 = {(R1, Y1): 1200000000, (R1, Y2): 3500000000}
RF0 = {(R1, Y2): 50000000}
PCT0 = F(20000000000 + 88000000000, 180000000000)                   # R3: tagihan kumulatif / nilai kontrak
BU3 = {y: H[(R3, y)] * F(65, 100) for y in (Y3, Y4)}                 # perkiraan biaya per unit R3
CAD0 = {(R1, Y2): 5 * (H[(R1, Y2)] * F(72, 100) - NRV[Y2])}
NETO0 = {}
for (r, y) in UNIT:
    k = (r, y); kj = KJ0.get(k, 0); ks = KS0.get(k, 0)
    sa(E11 + 'STOK_TERJUAL', ix(r=r, y=y), kj - ks); sa(E11 + 'STOK_PPJB', ix(r=r, y=y), SPJ0.get(k, 0)); sa(E11 + 'STOK_BANGUN', ix(r=r, y=y), SB0.get(k, 0))
    sa(E11 + 'STOK_SELESAI', ix(r=r, y=y), SS0.get(k, 0)); sa(E11 + 'KUM_JUAL', ix(r=r, y=y), kj); sa(E11 + 'KUM_SERAH', ix(r=r, y=y), ks)
    sa(E11 + 'UM_KUM', ix(r=r, y=y), UM0.get(k, 0)); sa(E11 + 'AKRESI_KUM', ix(r=r, y=y), AK0.get(k, 0))
    kp = kh = 0
    if r == R3: kp = PCT0 * kj * H[k]; kh = PCT0 * kj * BU3[y]
    sa(E11 + 'KUM_PDPT_WAKTU', ix(r=r, y=y), round(kp)); sa(E11 + 'KUM_HPP_WAKTU', ix(r=r, y=y), round(kh))
    neto = round(kp) - UM0.get(k, 0) - AK0.get(k, 0); NETO0[k] = neto
    sa(E11 + 'NETO_KONTRAK', ix(r=r, y=y), neto); sa(E11 + 'ASET_KONTRAK', ix(r=r, y=y), max(neto, 0)); sa(E11 + 'LIAB_KONTRAK', ix(r=r, y=y), max(-neto, 0))
    sa(E11 + 'TAGIHAN_SISA', ix(r=r, y=y), TS0.get(k, 0)); sa(E11 + 'KPR_TAHAN_SALDO', ix(r=r, y=y), KT0.get(k, 0))
    sa(E11 + 'UTANG_REFUND', ix(r=r, y=y), RF0.get(k, 0))
    sa(E11 + 'ASET_KOMISI', ix(r=r, y=y), round((kj - ks) * H[k] * F(str(KOM[y])))); sa(E11 + 'CAD_NRV', ix(r=r, y=y), round(CAD0.get(k, 0)))
RE0 = {R1: 34500000000, R2: 3000000000, R3: 143000000000 - round(sum(PCT0 * KJ0[(R3, y)] * BU3[y] for y in (Y3, Y4)))}
LAND = {  # r: bank m2, bank rp, kembang m2, kembang rp, re m2, um lahan, um kontraktor, retensi, utang kontraktor, provisi garansi, kum tagih
    R1: (0, 0, 3000, 3300000000, 13440, 0, 0, 3500000000, 1900000000, 900000000, 77500000000),
    R2: (30000, 22500000000, 5000, 5000000000, 2400, 0, 0, 400000000, 2000000000, 0, 8400000000),
    R3: (0, 0, 0, 0, 6400, 0, 4000000000, 5400000000, 5500000000, 0, 108000000000)}
for r, (bm, br, km, kr, rm, ul, uk, ret, uko, pg, kt) in LAND.items():
    sa(E11 + 'BANK_M2', ix(r=r), bm); sa(E11 + 'BANK_RP', ix(r=r), br); sa(E11 + 'KEMBANG_M2', ix(r=r), km); sa(E11 + 'KEMBANG_RP', ix(r=r), kr)
    sa(E11 + 'RE_M2', ix(r=r), rm); sa(E11 + 'RE_NETO', ix(r=r), RE0[r]); sa(E11 + 'RE_RP', ix(r=r), RE0[r]); sa(E11 + 'TAKSIRAN_BIAYA', ix(r=r), 0)
    sa(E11 + 'UM_LAHAN', ix(r=r), ul); sa(E11 + 'UM_KONTR', ix(r=r), uk); sa(E11 + 'UTANG_RETENSI', ix(r=r), ret); sa(E11 + 'UTANG_KONTRAKTOR', ix(r=r), uko)
    sa(E11 + 'PROVISI_GARANSI', ix(r=r), pg); sa(E11 + 'KUM_TAGIH_K', ix(r=r), kt); sa(E11 + 'KUM_BIAYA', ix(r=r), KUMB0[r])
# --- lapis umum
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 150000000000); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l='kendaraan proyek sewa'), 0); sa('L1.12.LIAB_SEWA', ix(l='kendaraan proyek sewa'), 0)
sa('L1.12.PREPAID_SALDO', '', 120000000); sa('L1.12.AKRUAL', '', 900000000); sa('L1.12.PROVISI', '', 200000000)
sa('L1.14.UTANG_BAHAN', '', 70000000); sa('L1.14.UTANG_LAIN', '', 1800000000)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 3500000000)
sa('L1.13.SALDO_PPN', '', 650000000); sa('L1.13.UTANG_PPH', '', 300000000); sa('L1.13.SALDO_PPH_FINAL', '', 250000000)
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 58000000)
sa('L1.13.MODAL', '', 300000000000); sa('L1.13.AKUM_OCI', '', 0)
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E5 + 'SALDO_BAHAN': 'PERS_BAHAN', E5 + 'ASET_KONTRAK': 'K5_ASET_KONTRAK',
         E5 + 'SALDO_MUKA': 'UM_JUAL', E5 + 'SALDO_DEPOSIT': 'K5_JAMINAN', E5 + 'SALDO_PUNGUT': 'K5_UTANG_PUNGUT', E5 + 'SALDO_SEWA_GL': 'K5_ASET_SEWA_GL',
         E5 + 'SALDO_INSENTIF': 'K5_INSENTIF_TANGGUH', E5 + 'SALDO_PROPERTI': 'K5_PROP_INV',
         E11 + 'BANK_RP': 'K15_PERS_BANK_TANAH', E11 + 'KEMBANG_RP': 'K15_PERS_TANAH_KEMBANG', E11 + 'RE_RP': 'K15_PERS_REAL_ESTAT', E11 + 'CAD_NRV': 'K15_CAD_NRV',
         E11 + 'UM_LAHAN': 'K15_UM_LAHAN', E11 + 'UM_KONTR': 'K15_UM_KONTRAKTOR', E11 + 'ASET_KONTRAK': 'K15_ASET_KONTRAK', E11 + 'ASET_KOMISI': 'K15_ASET_KOMISI',
         E11 + 'KPR_TAHAN_SALDO': 'K15_ASET_KPR_TAHAN', E11 + 'LIAB_KONTRAK': 'K15_LIAB_KONTRAK', E11 + 'UTANG_KONTRAKTOR': 'K15_UTANG_KONTRAKTOR',
         E11 + 'UTANG_RETENSI': 'K15_UTANG_RETENSI', E11 + 'UTANG_REFUND': 'K15_UTANG_REFUND', E11 + 'PROVISI_GARANSI': 'K15_PROVISI_GARANSI',
         E11 + 'TAKSIRAN_BIAYA': 'K15_TAKSIRAN_BIAYA',
         'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK', 'L1.12.PREPAID_SALDO': 'PREPAID',
         'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA',
         'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR',
         'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH',
         'L1.13.SALDO_PPH_FINAL': 'UTANG_PPH_FINAL', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL', 'L1.13.AKUM_OCI': 'AKUM_OCI',
         'L1.13.SALDO_LABA': 'SALDO_LABA'}
KREDIT = {'CKPN', 'AKUM', 'UTANG_BANK', 'AKRUAL', 'PROVISI', 'LIAB_SEWA', 'UTANG_USAHA', 'UTANG_LAIN', 'UM_JUAL', 'K5_JAMINAN', 'K5_UTANG_PUNGUT', 'K15_CAD_NRV',
          'K15_LIAB_KONTRAK', 'K15_UTANG_KONTRAKTOR', 'K15_UTANG_RETENSI', 'K15_UTANG_REFUND', 'K15_PROVISI_GARANSI', 'K15_TAKSIRAN_BIAYA', 'UTANG_PPH_FINAL',
          'UTANG_GAJI', 'UTANG_BPJS', 'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'UTANG_PPN', 'UTANG_PPH', 'MODAL', 'AKUM_OCI', 'SALDO_LABA'}
TB = {}
for id_, idx, v in SA:
    if id_ not in mapsa: continue                       # kuantitas dan memo pembuka (unit, luas, kumulatif) tidak berakun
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
l3eng = {}                                          # baris L3 -> engine (masuk_ke), untuk cek anggota per lingkup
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
        else: assert any((d, x, a) in angset for x in ('E5', 'E11', 'L1')), (id_, kv)
assert len({(a, b, c) for a, b, c, _ in IS}) == len(IS)
akun_ok = {r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
ps = {r['id'] for r in rd(OUT + '/POS-SALDO.csv')}
for id_, idx, _ in SA: assert id_ in ps, id_
l3_asumsi = [i for i, r in reg.items() if r['lapis'] == '3' and r['tipe'] == 'ASUMSI']
terisi = {r[0] for r in IS}
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba))
print('ASUMSI lapis khusus diisi', len([i for i in l3_asumsi if i in terisi]), 'dari', len(l3_asumsi), '| tidak diisi:', [i for i in l3_asumsi if i not in terisi])
