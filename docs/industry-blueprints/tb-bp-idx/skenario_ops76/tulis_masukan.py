"""Menulis masukan REKAAN OPS-76 (operator telekomunikasi terpadu rekaan, DUA ENGINE), tiga bulan BP Jan-Mar 2027.

  engine E5 (kapasitas per satuan waktu): kapasitas grosir dan menara - jalur sewa dan hak guna (unit-bulan, kanal grosir dan korporasi
           kapasitas) dan slot menara dan serat (slot-bulan, kanal penyewa menara dan serat). Blok konsesi E5 dipakai untuk hak penggunaan
           frekuensi (aset takberwujud, garis lurus atas sisa masa izin) dan pungutan regulator atas pendapatan grosir (bagi hasil); blok sewa
           untuk sewa menara garis lurus, insentif penyewa, dan menara disewakan sebagai properti investasi.
  engine E10 (pelanggan berlangganan): seluler prabayar, seluler pascabayar, fixed broadband, dan mitra interkoneksi dan roaming - pelanggan,
           ARPU, churn, data berjenjang, perangkat genggam bundel dan modem dipasang, aktivasi, prabayar, komisi, biaya per pemakaian (frekuensi,
           sewa situs pihak lain, listrik situs, interkoneksi), pool jaringan. Kanal milik engine ini: keempat kanal ritel dan interkoneksi.
Aliran antar-engine: (1) PENJUALAN INTERNAL: 30% jalur sewa ditagih kanal grosir (E5) dipakai jaringan ritel sendiri sebagai backhaul
(PORSI_INTERNAL E5) dan dicatat E10 sebagai biaya pasokan (VOL_DISTRIBUSI x BIAYA_PASOKAN_UNIT = unit internal x tarif kapasitas), dieliminasi
sekali di laporan; (2) biaya bersama lapis umum (SDM langsung, tidak langsung, staf, penyusutan jaringan) dibagi PORSI_BERSAMA 35% kapasitas,
65% pelanggan; (3) kanal dipakai bersama: keenam kanal terdaftar di lapis umum dan kedua engine (piutang, CKPN, PPN per kanal membaca L2.IF
jumlah kedua engine), kanal milik engine lain dikosongkan (cek lapis khusus CEK_KEPEMILIKAN_KANAL); (4) pita frekuensi, situs disewa, dan
listrik situs dibagi ke paket E10 menurut porsi lapis khusus; pos laporan lapis khusus menjumlah kedua engine (listrik, perawatan, penyusutan,
pungutan regulator, aset kontrak).
Lapis umum berangkat dari masukan OPS-40 (engine E5 sama): baris tanpa kanal disalin, sisanya ditulis ulang sesuai skala.
Isian ditulis pada lapis paling khusus (diperiksa di bawah). Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
"""
import csv, os
from fractions import Fraction as F

B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/OPS-76'
MAS = OUT + '/masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E5, E10 = 'L3.OPS76.', 'L2.E5.', 'L2.E10.'
M9, J = 1000000000, 1000000

# ------------------------------------------------------------------ anggota
JS, SM = 'jalur sewa dan hak guna', 'slot menara dan serat'
CPR, CPS, CFB, CIC = 'penjualan prabayar lewat distributor', 'langganan pascabayar', 'layanan fixed broadband', 'interkoneksi dan roaming'
CGR, CMN = 'grosir dan korporasi kapasitas', 'penyewa menara dan serat'
C = [CPR, CPS, CFB, CIC, CGR, CMN]                                       # kanal bersama: daftar sama di lapis umum dan kedua engine
LT, SC, LS, BG = 'layanan tambahan tidak dipakai', 'suku cadang situs', 'listrik situs menara', 'bahan bakar genset'
HF, PR = 'hak penggunaan frekuensi', 'pungutan regulator pendapatan grosir'
JT = 'judul tidak dipakai'
G5 = ['upah tidak langsung situs', 'gaji staf situs', 'penyusutan menara dan serat', 'listrik situs', 'air situs', 'pemeliharaan alat situs',
      'pemeliharaan bangunan situs', 'kebersihan dan keamanan situs', 'mutu dan keselamatan situs', 'asuransi situs']        # urutan SUSUN_g E5
PRA, PAS, FBB, MIT = 'paket seluler prabayar', 'paket seluler pascabayar', 'paket fixed broadband', 'mitra interkoneksi dan roaming'
O10 = [PRA, PAS, FBB, MIT]
JD, JT2 = 'jenjang dasar', 'jenjang tambahan'
HP, MD = 'perangkat genggam bundel', 'modem dan router pelanggan'
WS, WT = 'jaringan akses seluler', 'jaringan akses tetap'
YIC, YHF, YSW, YLS = 'interkoneksi menit keluar', 'hak penggunaan frekuensi', 'sewa situs pihak lain', 'listrik situs'
FT = 'fase teknologi tidak dipakai'
G10 = ['biaya SDM operasi jaringan', 'upah tidak langsung jaringan', 'gaji staf jaringan', 'penyusutan fasilitas jaringan', 'pusat data dan kolokasi',
       'keamanan jaringan', 'pemeliharaan jaringan dan platform', 'asuransi jaringan']                                         # urutan SUSUN_g E10
GANTI = {'bangunan gudang berpendingin': 'serat optik dan transmisi', 'mesin pendingin': 'perangkat jaringan inti dan radio',
         'rak dan pendingin baru': 'perangkat radio baru', 'forklift sewa': 'lahan situs sewa'}
BASIS = {JS: 'BULANAN', SM: 'BORONG'}                                    # perawatan slot menara dikerjakan borongan per slot


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v) if not isinstance(v, F) else v
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang40 = rd(SUMBER + '/anggota.csv'); is40 = rd(SUMBER + '/isian.csv')

W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['c', 'L1', c, ''] for c in C]
ang += [['t', 'E5', t, f'L2.E5.BASIS_UPAH={BASIS[t]}'] for t in (JS, SM)] + [['c', 'E5', c, ''] for c in C] + [['q', 'E5', LT, ''], ['m', 'E5', SC, '']]
ang += [['j', 'E5', j, ''] for j in (LS, BG)] + [['o', 'E5', o, ''] for o in (HF, PR)] + [['w', 'E5', JT, '']] + [['g', 'E5', g, ''] for g in G5]
ang += [['o', 'E10', o, ''] for o in O10] + [['c', 'E10', c, ''] for c in C] + [['t', 'E10', t, ''] for t in (JD, JT2)] + [['v', 'E10', v, ''] for v in (HP, MD)]
ang += [['w', 'E10', w, ''] for w in (WS, WT)] + [['y', 'E10', y, ''] for y in (YIC, YHF, YSW, YLS)] + [['h', 'E10', FT, '']] + [['g', 'E10', g, ''] for g in G10]
for a in ang40:                                                           # dimensi lapis umum dari OPS-40, aset dan sewa dinamai ulang
    if a['lingkup'] == 'E5': continue
    ang.append([a['dimensi'], a['lingkup'], GANTI.get(a['anggota'], a['anggota']), a['atribut']])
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
TULIS_ULANG = ('L1.8.', 'L1.14.', 'L1.11.', 'L1.12.', 'L1.13.PORSI_KENA_PPN', 'L1.13.PORSI_PPN_MASUKAN', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.13.BAYAR_PPH29',
               'L1.13.KOREKSI', 'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.9.TARIF_JAM_HARIAN', 'L1.9.IMBALAN_KERJA',
               'L1.9.BAYAR_PESANGON', 'L1.9.UKUR_ULANG', 'L1.10.', 'L1.18.BIAYA_BERSAMA', 'L1.15.LAIN_LAIN', 'L1.15.PDPT_BUNGA')
for r in is40:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], r['indeks'], r['periode'], r['nilai'])
for r in is40:                                                            # sewa dan aset: hanya baris tanpa angka skala yang disalin, nama diganti
    if r['id'] in ('L1.12.HARI_AKRUAL', 'L1.12.MASA_MANFAAT', 'L1.12.TUJUAN_SEWA', 'L1.12.DISKONTO'):
        idx = r['indeks']
        for a, b in GANTI.items(): idx = idx.replace('=' + a, '=' + b)
        add(r['id'], idx, r['periode'], r['nilai'])
add('L1.1.KURS', '', '*', 16200)
SDM = {'LANGSUNG': (180, 9500000, 1500000), 'TIDAK_LANGSUNG': (60, 7500000, 1000000), 'STAF_PABRIK': (40, 16000000, 3000000), 'JUAL': (70, 12000000, 3000000),
       'UMUM': (60, 16000000, 4000000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 32000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 70 * J)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 90 * J); add('L1.9.UKUR_ULANG', '', '2027-03', 30 * J)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 70 * J), ('UTIL_KANTOR', 25 * J), ('PROFESIONAL', 180 * J), ('ATK', 10 * J), ('TI', 90 * J), ('KOMUNIKASI', 20 * J),
             ('PERJALANAN', 45 * J), ('IZIN', 50 * J), ('ASURANSI', 20 * J), ('BANK', 12 * J)):
    add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 400 * J)
add('L1.12.PROVISI_BEBAN', '', '2027-02', 60 * J); add('L1.12.PROVISI_PAKAI', '', '2027-03', 20 * J)   # pembongkaran situs (F_PROVISI_BONGKAR)
add('L1.15.LAIN_LAIN', '', '2027-03', 35 * J)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 25 * J)
# beban penjualan: promosi ritel; tanpa komisi lapis umum (komisi distributor = diskon prabayar E10, komisi pelanggan = aset komisi E10)
addb('L1.8.PROMOSI_DASAR', '', (1500 * J, 1200 * J, 1700 * J))
for c, ck, dso in ((CPR, 0.005, 7), (CPS, 0.03, 30), (CFB, 0.02, 25), (CIC, 0.01, 60), (CGR, 0.01, 45), (CMN, 0.005, 45)):
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 0.9)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 30)
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal
    'serat optik dan transmisi': ('PABRIK', 180, 3 * M9, '2020-01', 60 * M9, 12 * M9),
    'perangkat jaringan inti dan radio': ('PABRIK', 96, 4 * M9, '2023-01', 120 * M9, 45 * M9),
    'perangkat radio baru': ('PABRIK', 96, 300 * J, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 200 * J, '2023-01', 1800 * J, 900 * J),
    'peralatan kantor': ('UMUM', 48, None, '2025-01', 1200 * J, 600 * J)}
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='perangkat radio baru'), '2027-01', 3 * M9); add('L1.11.CAPEX', ix(a='perangkat radio baru'), '2027-02', 2 * M9)
add('L1.11.BULAN_SIAP', ix(a='perangkat radio baru'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 950 * J)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 960 * J)                    # premi asuransi jaringan dan aset setahun
add('L1.12.MULAI_SEWA', ix(l='lahan situs sewa'), '*', '2027-02'); add('L1.12.MASA_SEWA', ix(l='lahan situs sewa'), '*', 60)
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l='lahan situs sewa'), t, 120 * J)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.095), ('rekening koran', 'REVOLVER', 0.11)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 1200 * J)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 25 * M9); add('L1.12.KAS_MIN', '', '*', 8 * M9)
for t in T: add('L1.13.PPH25', '', t, 1800 * J); add('L1.13.KOREKSI', '', t, 60 * J)
for t, v in zip(T, (650 * J, 670 * J, 690 * J)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 1500 * J); add('L1.13.DIVIDEN', '', '2027-03', 8 * M9)

# ================================================================== ENGINE E5 (kapasitas grosir dan menara) - lapis khusus lebih dahulu
# Februari: pesanan jalur sewa turun (di bawah minimum kontrak) -> okupansi di bawah normal, kapasitas menganggur
add(K3 + 'KAPASITAS_TERPASANG', '', '*', 400)
addb(K3 + 'KAPASITAS_DIPESAN', '', (330, 250, 345)); add(K3 + 'TARIF_KAPASITAS', '', '*', 9 * J)
addb(K3 + 'SITUS_MENARA', '', (600, 600, 610)); add(K3 + 'SLOT_PER_SITUS', '', '*', 3)
addb(K3 + 'PENYEWA_PER_SITUS', '', (1.75, 1.75, 1.76)); add(K3 + 'TARIF_SEWA_MENARA', '', '*', 11 * J)
addb(K3 + 'HARI_TUTUP_E5', ix(t=JS), (0, 1, 0))                      # jendela pemeliharaan jaringan transmisi
add(K3 + 'UNIT_TUTUP_E5', ix(t=SM), '2027-03', 30)                  # 30 slot diperkuat strukturnya, tidak dapat disewakan
add(K3 + 'LUAS_UNIT_E5', ix(t=JS), '*', 2); add(K3 + 'LUAS_UNIT_E5', ix(t=SM), '*', 15)
add(K3 + 'MIN_TAGIH_E5', ix(t=JS, c=CGR), '*', 280)                  # komitmen minimum kontrak grosir (berlaku di Februari)
add(K3 + 'DISKON_PCT_E5', ix(t=SM, c=CMN), '*', 0.04)                # potongan penyewa jangkar
add(K3 + 'KLAIM_PCT_E5', ix(t=SM, c=CMN), '*', 0.003)                # klaim ketersediaan situs di bawah perjanjian layanan
add(K3 + 'TARIF_SELISIH_E5', ix(t=SM, c=CMN), '*', 350000)          # sewa menara dengan eskalasi tetap: diakui garis lurus di atas tagihan
addb(K3 + 'TERIMA_MUKA_E5', ix(c=CGR), (1800 * J, 0, 900 * J)); add(K3 + 'MASA_MUKA_E5', ix(c=CGR), '*', 36)   # hak guna tak dapat dicabut dibayar di muka
add(K3 + 'DEPOSIT_TERIMA_E5', ix(c=CMN), '2027-01', 300 * J); add(K3 + 'DEPOSIT_KEMBALI_E5', ix(c=CMN), '2027-03', 100 * J)
add(K3 + 'DEPOSIT_POTONG_E5', ix(c=CMN), '2027-02', 20 * J)
add(K3 + 'PUNGUT_PCT_E5', ix(c=CMN), '*', 0.01)                       # retribusi menara dipungut atas nama pemerintah daerah
add(K3 + 'HARI_BELUM_TAGIH_E5', ix(c=CGR), '*', 5); add(K3 + 'HARI_BELUM_TAGIH_E5', ix(c=CMN), '*', 10)
add(K3 + 'INSENTIF_BAYAR_E5', ix(c=CMN), '2027-02', 240 * J); add(K3 + 'MASA_INSENTIF_E5', ix(c=CMN), '*', 24)
add(K3 + 'CAPEX_PROPERTI_E5', '', '2027-02', 1500 * J); add(K3 + 'CAPEX_PROPERTI_E5', '', '2027-03', 2 * M9)   # menara baru untuk 10 situs
addb(K3 + 'BEBAN_JUAL_LAIN_E5', ix(c=CGR), (40 * J, 35 * J, 45 * J)); add(K3 + 'BEBAN_JUAL_LAIN_E5', ix(c=CMN), '*', 30 * J)
add(K3 + 'JAM_ORANG_UNIT_E5', ix(t=JS), '*', 1.5); add(K3 + 'JAM_ORANG_UNIT_E5', ix(t=SM), '*', 0.8)
for t in (JS, SM): add(K3 + 'BASIS_UPAH_E5', ix(t=t), '*', BASIS[t])
add(K3 + 'TARIF_BORONG_E5', ix(t=SM), '*', 150000)
add(K3 + 'JAM_ORANG_HARI_E5', '', '*', 8); add(K3 + 'HC_HARIAN_E5', '', '*', 10)
add(K3 + 'RESEP_UNIT_E5', ix(t=JS, m=SC), '*', 0.05); add(K3 + 'RESEP_UNIT_E5', ix(t=SM, m=SC), '*', 0.1)
add(K3 + 'HARGA_LOKAL_E5', ix(m=SC), '*', 1200000); addb(K3 + 'HARGA_USD_E5', ix(m=SC), (40, 40, 42)); add(K3 + 'DIO_BAHAN_E5', ix(m=SC), '*', 60)
add(K3 + 'ENERGI_UNIT_E5', ix(t=JS, j=LS), '*', 120); add(K3 + 'ENERGI_UNIT_E5', ix(t=SM, j=LS), '*', 450); add(K3 + 'ENERGI_UNIT_E5', ix(t=SM, j=BG), '*', 15)
add(K3 + 'HARGA_ENERGI_E5', ix(j=LS), '*', 1450); add(K3 + 'HARGA_ENERGI_E5', ix(j=BG), '*', 6800)
for k, v in (('LISTRIK', 150 * J), ('AIR', 10 * J), ('PEML_ALAT', 250 * J), ('PEML_BANG', 180 * J), ('KEBERSIHAN', 120 * J), ('MUTU', 60 * J), ('ASURANSI', 80 * J)):
    add(K3 + f'POOL_{k}_DASAR_E5', '', '*', v)
for g, v in {'upah tidak langsung situs': 0.1, 'listrik situs': 0.3, 'air situs': 0.4, 'pemeliharaan alat situs': 0.3}.items():
    add(K3 + 'POOL_VAR_PCT_E5', ix(g=g), '*', v)
add(K3 + 'OKUPANSI_NORMAL_E5', '', '*', 0.61)
add(K3 + 'JAM_ALAT_UNIT_E5', ix(t=JS), '*', 0.5); add(K3 + 'JAM_ALAT_UNIT_E5', ix(t=SM), '*', 0.3)
add(K3 + 'PORSI_BERSAMA_E5', '', '*', 0.35)
# konsesi: hak frekuensi (aset takberwujud), pungutan regulator atas pendapatan grosir (bagi hasil)
add(K3 + 'MODE_KONSESI_E5', ix(o=HF), '*', 'ASET_TAKBERWUJUD')
add(K3 + 'KEWAJIBAN_KONSESI_E5', ix(o=HF), '2027-01', 2400 * J)        # cicilan biaya izin pita tahunan terutang Januari
add(K3 + 'BAYAR_KONSESI_E5', ix(o=HF), '2027-03', 2400 * J)
add(K3 + 'TARIF_AKRESI_LIAB_E5', ix(o=HF), '*', 0.08)
addb(K3 + 'SISA_MASA_HAK', '', (120, 119, 118))
add(K3 + 'PCT_BAGI_E5', ix(o=PR), '*', 0.0175)
# engine E5: hanya sel tanpa pengisi lapis khusus
add(E5 + 'PORSI_INTERNAL', ix(c=CGR), '*', 0.3)                       # 30% jalur sewa grosir dipakai jaringan ritel sendiri (backhaul E10)
for g, v in {'LISTRIK': 60000, 'AIR': 2000, 'PEML_ALAT': 90000}.items(): add(E5 + f'POOL_{g}_TARIF', '', '*', v)   # listrik, alat per jam alat; air per unit terjual

# ================================================================== ENGINE E10 (seluler, fixed broadband, interkoneksi) - lapis khusus lebih dahulu
addb(K3 + 'PEL_BARU_E10', ix(o=PRA, c=CPR), (14000, 12000, 15000)); addb(K3 + 'PEL_BARU_E10', ix(o=PAS, c=CPS), (900, 800, 1000))
addb(K3 + 'PEL_BARU_E10', ix(o=FBB, c=CFB), (1200, 1000, 1400))
add(K3 + 'CHURN_PCT_E10', ix(o=PRA), '*', 0.06); add(K3 + 'CHURN_PCT_E10', ix(o=PAS), '*', 0.015); addb(K3 + 'CHURN_PCT_E10', ix(o=FBB), (0.018, 0.02, 0.018))
for o in (PRA, PAS, FBB): add(K3 + 'PORSI_AKTIF_BARU_E10', ix(o=o), '*', 0.5)
addb(K3 + 'ARPU_E10', ix(o=PRA, c=CPR), (38000, 38000, 39000)); add(K3 + 'ARPU_E10', ix(o=PAS, c=CPS), '*', 145000)
add(K3 + 'ARPU_E10', ix(o=FBB, c=CFB), '*', 330000); add(K3 + 'ARPU_E10', ix(o=MIT, c=CIC), '*', 15 * J)   # biaya port per mitra
add(K3 + 'VOL_PEL_E10', ix(o=PRA, c=CPR), '*', 12); add(K3 + 'VOL_PEL_E10', ix(o=PAS, c=CPS), '*', 25)       # GB per pelanggan
addb(K3 + 'VOL_PEL_E10', ix(o=MIT, c=CIC), (400000, 370000, 410000))                                        # menit masuk per mitra
for o, bd, ta in ((PRA, 10, 4000), (PAS, 20, 3000)):
    add(K3 + 'BATAS_ATAS_E10', ix(o=o, t=JD), '*', bd); add(K3 + 'BATAS_BAWAH_E10', ix(o=o, t=JT2), '*', bd); add(K3 + 'TARIF_JENJANG_E10', ix(o=o, t=JT2), '*', ta)
add(K3 + 'BATAS_ATAS_E10', ix(o=MIT, t=JD), '*', 300000); add(K3 + 'TARIF_JENJANG_E10', ix(o=MIT, t=JD), '*', 110)
add(K3 + 'BATAS_BAWAH_E10', ix(o=MIT, t=JT2), '*', 300000); add(K3 + 'TARIF_JENJANG_E10', ix(o=MIT, t=JT2), '*', 90)
add(K3 + 'DISKON_PCT_E10', ix(o=PRA, c=CPR), '*', 0.08)               # marjin distributor voucher
add(K3 + 'DISKON_PCT_E10', ix(o=PAS, c=CPS), '*', 0.03); addb(K3 + 'DISKON_PCT_E10', ix(o=FBB, c=CFB), (0.05, 0.05, 0.07))
add(K3 + 'PERANGKAT_BARU_E10', ix(o=PAS, v=HP), '*', 0.3); add(K3 + 'PERANGKAT_BARU_E10', ix(o=FBB, v=MD), '*', 1)
add(K3 + 'PORSI_DIJUAL_E10', ix(v=HP), '*', 1); add(K3 + 'PORSI_DIJUAL_E10', ix(v=MD), '*', 0.2)
add(K3 + 'BAYAR_PERANGKAT_E10', ix(o=PAS, v=HP), '*', 1500000); add(K3 + 'BAYAR_PERANGKAT_E10', ix(o=FBB, v=MD), '*', 200000)
add(K3 + 'SSP_PERANGKAT_E10', ix(v=HP), '*', 4000000); add(K3 + 'SSP_PERANGKAT_E10', ix(v=MD), '*', 600000)
add(K3 + 'SSP_BERULANG_E10', ix(o=PAS), '*', 3480000); add(K3 + 'SSP_BERULANG_E10', ix(o=FBB), '*', 3960000)
add(K3 + 'KOMITMEN_KONTRAK_E10', ix(o=PAS), '*', 3480000); add(K3 + 'KOMITMEN_KONTRAK_E10', ix(o=FBB), '*', 3960000)
for o, u in ((PRA, 16), (PAS, 40), (FBB, 48), (MIT, 60)): add(K3 + 'UMUR_PELANGGAN_E10', ix(o=o), '*', u)
add(K3 + 'BIAYA_AKTIVASI_E10', ix(o=PAS, c=CPS), '*', 50000); add(K3 + 'BIAYA_AKTIVASI_E10', ix(o=FBB, c=CFB), '*', 250000)
add(K3 + 'PORSI_PRABAYAR_E10', ix(o=PRA), '*', 1); add(K3 + 'PORSI_PRABAYAR_E10', ix(o=FBB), '*', 0.25)
add(K3 + 'HARI_MUKA_E10', ix(o=PRA), '*', 25); add(K3 + 'HARI_MUKA_E10', ix(o=FBB), '*', 30)
add(K3 + 'PORSI_KEDALUWARSA_E10', ix(o=PRA), '*', 0.02)               # pulsa kedaluwarsa
for o, h in ((PAS, 12), (FBB, 10), (MIT, 30)): add(K3 + 'HARI_BELUM_TAGIH_E10', ix(o=o), '*', h)
for c in (CPR, CPS, CFB, CIC): add(K3 + 'PUNGUTAN_PCT_E10', ix(c=c), '*', 0.0175)
add(K3 + 'HARI_BAYAR_PUNGUTAN_E10', '', '*', 30)
add(K3 + 'HARGA_LOKAL_E10', ix(v=HP), '*', 50000); addb(K3 + 'HARGA_USD_E10', ix(v=HP), (210, 210, 205))
add(K3 + 'HARGA_LOKAL_E10', ix(v=MD), '*', 20000); add(K3 + 'HARGA_USD_E10', ix(v=MD), '*', 25)
add(K3 + 'DIO_PERANGKAT_E10', ix(v=HP), '*', 30); add(K3 + 'DIO_PERANGKAT_E10', ix(v=MD), '*', 45)
add(K3 + 'HARGA_PASANG_E10', ix(v=MD), '*', 520000)
add(K3 + 'UMUR_PERANGKAT_E10', ix(v=HP), '*', 24); add(K3 + 'UMUR_PERANGKAT_E10', ix(v=MD), '*', 48)
add(K3 + 'KOMISI_UNIT_E10', ix(o=PRA, c=CPR), '*', 5000); add(K3 + 'KOMISI_UNIT_E10', ix(o=PAS, c=CPS), '*', 250000)
add(K3 + 'KOMISI_UNIT_E10', ix(o=FBB, c=CFB), '*', 300000)
add(K3 + 'HARGA_BIAYA_E10', ix(y=YIC), '*', 150); add(K3 + 'HARGA_BIAYA_E10', ix(y=YHF), '*', 25 * J)   # per menit; per MHz per bulan
add(K3 + 'HARGA_BIAYA_E10', ix(y=YSW), '*', 8 * J); add(K3 + 'HARGA_BIAYA_E10', ix(y=YLS), '*', 1450)   # per situs per bulan; per kWh
add(K3 + 'MENIT_KELUAR_MITRA', '', '*', 350000)
add(K3 + 'LEBAR_PITA', '', '*', 60)
add(K3 + 'PORSI_PITA', ix(o=PRA), '*', 0.6); add(K3 + 'PORSI_PITA', ix(o=PAS), '*', 0.15)   # sisa 25% pita dipakai layanan grosir (E5)
add(K3 + 'SITUS_DISEWA', '', '*', 400); addb(K3 + 'KWH_SITUS', '', (1500000, 1380000, 1520000))
add(K3 + 'PORSI_SITUS', ix(o=PRA), '*', 0.6); add(K3 + 'PORSI_SITUS', ix(o=PAS), '*', 0.2); add(K3 + 'PORSI_SITUS', ix(o=FBB), '*', 0.2)
add(K3 + 'HARI_TEMPO_DISTRIBUTOR', '', '*', 7)
add(K3 + 'MUATAN_PEL_E10', ix(o=PRA), '*', 0.5); add(K3 + 'MUATAN_PEL_E10', ix(o=PAS), '*', 0.8); add(K3 + 'MUATAN_PEL_E10', ix(o=FBB), '*', 2.5)
for o, w in ((PRA, WS), (PAS, WS), (FBB, WT), (MIT, WS)): add(K3 + 'PORSI_SEGMEN_E10', ix(o=o, w=w), '*', 1)
add(K3 + 'KAP_JARINGAN_E10', ix(w=WS), '*', 160000)
addb(K3 + 'KAP_JARINGAN_E10', ix(w=WT), (100000, 100000, 125000))    # tambahan kapasitas akses tetap Maret -> utilisasi di bawah normal
for k, v in (('PUSAT_DATA', 650 * J), ('KEAMANAN', 200 * J), ('PEML_PLATFORM', 900 * J), ('ASURANSI', 90 * J)): add(K3 + f'POOL_{k}_DASAR_E10', '', '*', v)
for g, v in {'pusat data dan kolokasi': 0.4, 'pemeliharaan jaringan dan platform': 0.3, 'upah tidak langsung jaringan': 0.1}.items():
    add(K3 + 'POOL_VAR_PCT_E10', ix(g=g), '*', v)
add(K3 + 'KAP_NORMAL_E10', '', '*', 0.72)
for o, jo, jm, lu in ((PRA, 6000, (30000, 28000, 31000), 600), (PAS, 3000, (9000, 8500, 9500), 300), (FBB, 5000, (20000, 19000, 21000), 900), (MIT, 300, (1500, 1400, 1500), 50)):
    add(K3 + 'JAM_ORANG_PLAN_E10', ix(o=o), '*', jo); addb(K3 + 'JAM_MESIN_PLAN_E10', ix(o=o), jm); add(K3 + 'LUAS_PLAN_E10', ix(o=o), '*', lu)
add(K3 + 'PORSI_BERSAMA_E10', '', '*', 0.65)
# engine E10: hanya sel tanpa pengisi lapis khusus
add(E10 + 'PAKAI_BIAYA', ix(o=PRA, y=YIC), '*', 20); add(E10 + 'PAKAI_BIAYA', ix(o=PAS, y=YIC), '*', 45)   # menit keluar ke jaringan lain per pelanggan
add(E10 + 'MENIT_HENTI', ix(o=FBB), '2027-02', 300); add(E10 + 'MENIT_TARGET', ix(o=FBB), '*', 60); add(E10 + 'TARIF_KREDIT', ix(o=FBB), '*', 20)
add(E10 + 'GARANSI_PCT', ix(o=PAS), '*', 0.01); add(E10 + 'PORSI_SELESAI_GARANSI', '', '*', 0.2)
add(E10 + 'BEBAN_RUGI_KONTRAK', '', '2027-02', 90 * J); add(E10 + 'PAKAI_RUGI_KONTRAK', '', '2027-03', 30 * J)   # kontrak korporasi fixed merugi
add(E10 + 'PORSI_PERPANJANG', ix(o=PAS), '*', 0.03); add(E10 + 'KOMISI_PERP_UNIT', ix(o=PAS), '*', 50000)
for o, tk, bt in ((PRA, 0.01, 15000), (PAS, 0.05, 30000), (FBB, 0.12, 60000)):
    add(E10 + 'TIKET_PER_PEL', ix(o=o), '*', tk); add(E10 + 'BIAYA_TIKET', ix(o=o), '*', bt)
add(E10 + 'JAM_OPERASI', '', '*', 16000); add(E10 + 'JAM_PRODUKTIF', '', '*', 160)
add(E10 + 'UMUR_MANFAAT', '', '*', 36)                                 # sistem tagih dan aplikasi pelanggan yang sudah dipakai
add(E10 + 'POOL_PUSAT_DATA_TARIF', '', '*', 8000); add(E10 + 'POOL_PEML_PLATFORM_TARIF', '', '*', 1000)   # per jam server; per pelanggan ditagih
# pasokan backhaul internal dari E5: unit internal = 30% jalur sewa ditagih kanal grosir (Februari: minimum tagih 280) x tarif kapasitas
addb(E10 + 'VOL_DISTRIBUSI', '', (F(330 * 3, 10), F(280 * 3, 10), F(345 * 3, 10))); add(E10 + 'BIAYA_PASOKAN_UNIT', '', '*', 9 * J)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo awal dan neraca saldo pembuka 31 Des 2026
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 20 * M9)
PIUT = {CPR: (0, 0.005), CPS: (4700 * J, 0.03), CFB: (6500 * J, 0.02), CIC: (1900 * J, 0.01), CGR: (3200 * J, 0.01), CMN: (16500 * J, 0.005)}
for c, (p, ck) in PIUT.items(): sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), F(p) * F(str(ck)))
for c in C:
    ak, mk, dp = {CGR: (500 * J, 5400 * J, 0), CMN: (3600 * J, 0, 2 * M9)}.get(c, (0, 0, 0))
    sa(E5 + 'ASET_KONTRAK', ix(c=c), ak); sa(E5 + 'SALDO_MUKA', ix(c=c), mk); sa(E5 + 'SALDO_DEPOSIT', ix(c=c), dp)
    sa(E5 + 'SALDO_PUNGUT', ix(c=c), 100 * J if c == CMN else 0)
    sa(E5 + 'SALDO_SEWA_GL', ix(c=c), 1200 * J if c == CMN else 0); sa(E5 + 'SALDO_INSENTIF', ix(c=c), 600 * J if c == CMN else 0)
sa(E5 + 'SALDO_PROPERTI', '', 42 * M9)
sa(E5 + 'STOK_UNIT', ix(m=SC), 250); sa(E5 + 'SALDO_BAHAN', ix(m=SC), 250 * 1850000)
sa(E5 + 'SALDO_HAK', ix(o=HF), 24 * M9); sa(E5 + 'SALDO_UTANG_BAGI', ix(o=PR), 230 * J); sa(E5 + 'SALDO_LIAB_KONS', ix(o=HF), 0)
sa(E10 + 'PEL_AKHIR', ix(o=PRA, c=CPR), 180000); sa(E10 + 'PEL_AKHIR', ix(o=PAS, c=CPS), 25000); sa(E10 + 'PEL_AKHIR', ix(o=FBB, c=CFB), 30000)
sa(E10 + 'PEL_AKHIR', ix(o=MIT, c=CIC), 14)
sa(E10 + 'ARPU_BP', ix(o=PRA, c=CPR), 38000); sa(E10 + 'ARPU_BP', ix(o=PAS, c=CPS), 145000); sa(E10 + 'ARPU_BP', ix(o=FBB, c=CFB), 330000)
sa(E10 + 'ARPU_BP', ix(o=MIT, c=CIC), 15 * J)
sa(E10 + 'ASET_BUNDEL', ix(o=PAS, c=CPS), 1600 * J); sa(E10 + 'ASET_BUNDEL', ix(o=FBB, c=CFB), 200 * J)
sa(E10 + 'SALDO_AKTIVASI', ix(o=PAS, c=CPS), 80 * J); sa(E10 + 'SALDO_AKTIVASI', ix(o=FBB, c=CFB), 500 * J)
sa(E10 + 'SALDO_MUKA', ix(o=PRA, c=CPR), 6400 * J); sa(E10 + 'SALDO_MUKA', ix(o=FBB, c=CFB), 2400 * J)
sa(E10 + 'ASET_BELUM_TAGIH', ix(o=PAS, c=CPS), 1400 * J); sa(E10 + 'ASET_BELUM_TAGIH', ix(o=FBB, c=CFB), 2400 * J)
sa(E10 + 'ASET_BELUM_TAGIH', ix(o=MIT, c=CIC), 850 * J)
sa(E10 + 'ASET_KOMISI', ix(o=PRA, c=CPR), 500 * J); sa(E10 + 'ASET_KOMISI', ix(o=PAS, c=CPS), 4500 * J); sa(E10 + 'ASET_KOMISI', ix(o=FBB, c=CFB), 5 * M9)
sa(E10 + 'SALDO_PUNGUTAN', '', 370 * J)
sa(E10 + 'STOK_UNIT', ix(v=HP), 600); sa(E10 + 'SALDO_PERANGKAT', ix(v=HP), 600 * 3450000)
sa(E10 + 'STOK_UNIT', ix(v=MD), 2000); sa(E10 + 'SALDO_PERANGKAT', ix(v=MD), 2000 * 425000)
sa(E10 + 'ASET_PERANGKAT', ix(v=HP), 0); sa(E10 + 'ASET_PERANGKAT', ix(v=MD), 14 * M9)
sa(E10 + 'ASET_PL_SIAP', '', 4800 * J); sa(E10 + 'ASET_PL_DEV', '', 0)
sa(E10 + 'SALDO_GARANSI', '', 60 * J); sa(E10 + 'PROVISI_RUGI', '', 0)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 80 * M9); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l='lahan situs sewa'), 0); sa('L1.12.LIAB_SEWA', ix(l='lahan situs sewa'), 0)
sa('L1.12.PREPAID_SALDO', '', 240 * J); sa('L1.12.AKRUAL', '', 2600 * J); sa('L1.12.PROVISI', '', 900 * J)
sa('L1.14.UTANG_BAHAN', '', 1 * M9); sa('L1.14.UTANG_LAIN', '', 15 * M9)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 6 * M9)
sa('L1.13.SALDO_PPN', '', 2200 * J); sa('L1.13.UTANG_PPH', '', 1500 * J); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 630 * J)
sa('L1.13.MODAL', '', 150 * M9); sa('L1.13.AKUM_OCI', '', 0)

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
L3_E10 = {K3 + x for x in 'LEBAR_PITA PORSI_PITA SITUS_DISEWA KWH_SITUS PORSI_SITUS'.split()}
def lingkup(i):                                     # lingkup baris isian: engine baris L2, engine tujuan masuk_ke atau pemakai untuk L3, selain itu L1
    if i.startswith('L2.E'): return i.split('.')[1]
    if i.startswith(K3):
        mk = reg[i]['masuk_ke']
        if mk: return mk.split('.')[1]
        return 'E10' if i in L3_E10 else 'E5'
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
