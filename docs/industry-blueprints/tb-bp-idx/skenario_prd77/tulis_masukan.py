"""Menulis masukan REKAAN PRD-77 (produsen listrik swasta rekaan, DUA ENGINE), tiga bulan BP Jan-Mar 2027.

  engine E3 (konversi rendemen): pembangkitan - dua unit pembangkit termal 50 MW bruto; produk listrik neto terkirim (kWh), bahan bakar utama
           (MMBtu) dan bahan kimia dan penolong; rendemen neto = 1 - pemakaian sendiri. Engine ini TIDAK punya pendapatan (penjaga
           L3.PRD77.CEK_E3_TANPA_PENDAPATAN): harga jual kosong, biaya pembangkitan menjadi beban pokok engine ini.
  engine E5 (kapasitas per satuan waktu, blok konsesi): perjanjian jual beli tenaga listrik - kapasitas kontrak tersedia (MW-jam) dan
           energi neto terkirim (kWh) dijual ke pembeli tunggal; perjanjian dicatat CAMPURAN (60% nilai konstruksi dijamin pembayaran
           kapasitas -> aset keuangan berbunga efektif; sisanya hak konsesi diamortisasi); pembangunan sistem tambahan oleh kontraktor EPC.
Aliran antar-engine: (1) energi diminta pembeli menurut dispatch (L3.PRD77.KWH_DIMINTA) menjadi volume produksi E3 DAN permintaan energi E5;
(2) hari henti overhaul E5 masuk waktu henti total pembangkit E3 (HENTI_TOTAL_PCT); (3) biaya bersama lapis umum dibagi PORSI_BERSAMA
85% pembangkitan / 15% penagihan; (4) kanal dipakai bersama di lapis umum. Tidak ada penjualan internal.
Lapis umum berangkat dari masukan OPS-40: baris tanpa kanal disalin, sisanya ditulis ulang sesuai skala; HARI_LIBUR nol (pembangkit 24 jam).
Kanal: hanya 'pembeli tunggal tenaga listrik'. Kanal 'konstruksi pembangkit' (catatan registry) TIDAK dipakai: PERMINTAAN_KAPASITAS tanpa
selektor kanal menggandakan permintaan kapasitas ke kanal konstruksi dan memotong pendapatan kapasitas separuh (CATATAN-PAKET.md celah 1;
bukti dengan KANAL_KONSTRUKSI = True). Pendapatan konstruksi ditempatkan di kanal pembeli (jalan sementara, dicatat).
Isian ditulis pada lapis paling khusus (diperiksa di bawah). Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py [konstruksi]
"""
import csv, os, sys
from fractions import Fraction as F

KANAL_KONSTRUKSI = len(sys.argv) > 1 and sys.argv[1] == 'konstruksi'   # True hanya untuk bukti celah 1 (tulis ke folder lain)
B = '/home/claude/backtest'
SUMBER = B + '/OPS-40/masukan'
OUT = B + '/PRD-77'
MAS = OUT + '/masukan' if not KANAL_KONSTRUKSI else '/tmp/p77_konstruksi_masukan'
os.makedirs(MAS, exist_ok=True)
T = ['2027-01', '2027-02', '2027-03']
K3, E3, E5 = 'L3.PRD77.', 'L2.E3.', 'L2.E5.'
M9, J = 1000000000, 1000000

# ------------------------------------------------------------------ anggota
BELI, KONS = 'pembeli tunggal tenaga listrik', 'konstruksi pembangkit'
C = [BELI, KONS] if KANAL_KONSTRUKSI else [BELI]
KAP, ENR = 'kapasitas kontrak tersedia', 'energi neto terkirim'
TP = [KAP, ENR]
PPA = 'perjanjian jual beli tenaga listrik'
LST = 'listrik neto terkirim'
UNIT = 'unit pembangkit'
BBU, KIM = 'bahan bakar utama', 'bahan kimia dan penolong'
AIRP = 'air baku pendingin'
ABU = 'abu sisa pembakaran'                                               # produk ikutan (ton), dijual ke industri bahan bangunan
M5, J5 = 'perlengkapan baca meter dan dokumen tagihan', 'listrik kantor penagihan'
G3 = ['SDM tidak langsung', 'staf pembangkit', 'penyusutan pembangkit', 'listrik pembangkit', 'air dan utilitas', 'pemeliharaan mesin', 'pemeliharaan bangunan',
      'keamanan dan rumah tangga', 'pemantauan emisi dan laboratorium', 'asuransi pembangkit']          # urutan SUSUN_g E3
G5 = ['SDM tidak langsung', 'staf penagihan', 'penyusutan bersama', 'listrik kantor', 'air dan utilitas', 'pemeliharaan perangkat', 'pemeliharaan ruang',
      'kebersihan dan keamanan', 'mutu layanan', 'asuransi operasi']                                       # urutan SUSUN_g E5
GANTI = {'bangunan gudang berpendingin': 'fasilitas pendukung dan jaringan interkoneksi', 'mesin pendingin': 'peralatan bengkel dan laboratorium',
         'rak dan pendingin baru': 'sistem pemantauan emisi baru', 'forklift sewa': 'alat angkat sewa'}


def W(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def num(v):
    v = F(v) if not isinstance(v, F) else v
    if v.denominator == 1: return str(v.numerator)
    return f"{float(v):.12f}".rstrip('0').rstrip('.')


def ix(**kw): return '|'.join(f'{k}={v}' for k, v in kw.items())


def ganti(idx):
    for a, b in GANTI.items(): idx = idx.replace('=' + a, '=' + b)
    return idx


rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8')))
ang40 = rd(SUMBER + '/anggota.csv'); is40 = rd(SUMBER + '/isian.csv')

W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [[t, d, 'BP'] for t, d in zip(T, (31, 28, 31))])
ang = [['c', 'L1', c, ''] for c in C]                                     # kanal bersama: daftar lapis umum = daftar tiap engine
ang += [['p', 'E3', LST, ''], ['s', 'E3', UNIT, 'L2.E3.BASIS_UPAH=BULANAN']] + [['c', 'E3', c, ''] for c in C]
ang += [['m', 'E3', m, ''] for m in (BBU, KIM)] + [['j', 'E3', AIRP, ''], ['b', 'E3', ABU, '']] + [['g', 'E3', g, ''] for g in G3]
ang += [['t', 'E5', t, 'L2.E5.BASIS_UPAH=BULANAN'] for t in TP] + [['c', 'E5', c, ''] for c in C] + [['m', 'E5', M5, ''], ['j', 'E5', J5, '']]
ang += [['o', 'E5', PPA, 'L2.E5.MODE_KONSESI=CAMPURAN']] + [['g', 'E5', g, ''] for g in G5]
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
TULIS_ULANG = ('L1.8.', 'L1.14.', 'L1.11.', 'L1.12.JENIS', 'L1.12.BUNGA_PCT', 'L1.12.ANGSURAN', 'L1.12.PLAFON', 'L1.12.KAS_MIN', 'L1.12.PREPAID_BAYAR',
               'L1.12.BAYAR_SEWA', 'L1.13.PORSI_KENA_PPN', 'L1.13.PORSI_PPN_MASUKAN', 'L1.13.PPH25', 'L1.13.DIVIDEN', 'L1.13.BAYAR_PPH29', 'L1.13.KOREKSI',
               'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.9.HC_DASAR', 'L1.9.GAJI_POKOK', 'L1.9.TUNJANGAN', 'L1.9.TARIF_JAM_HARIAN', 'L1.9.IMBALAN_KERJA',
               'L1.9.BAYAR_PESANGON', 'L1.9.UKUR_ULANG', 'L1.10.', 'L1.18.BIAYA_BERSAMA', 'L1.12.PROVISI_BEBAN', 'L1.12.PROVISI_PAKAI', 'L1.15.LAIN_LAIN',
               'L1.15.PDPT_BUNGA', 'L1.1.HARI_LIBUR')
for r in is40:
    if not r['id'].startswith('L1.') or r['id'].startswith(TULIS_ULANG): continue
    add(r['id'], ganti(r['indeks']), r['periode'], r['nilai'])
# pembangkit beroperasi 24 jam tiap hari: hari libur kosong, hari kerja = hari kalender (kapasitas E3 memakai HARI_KERJA)
SDM = {'LANGSUNG': (42, 7500000, 1500000), 'TIDAK_LANGSUNG': (30, 6500000, 1000000), 'STAF_PABRIK': (16, 14000000, 3000000), 'JUAL': (3, 15000000, 3000000),
       'UMUM': (22, 16000000, 4000000)}
for k, (hc, gp, tj) in SDM.items():
    add('L1.9.HC_DASAR', ix(k=k), '*', hc); add('L1.9.GAJI_POKOK', ix(k=k), '*', gp); add('L1.9.TUNJANGAN', ix(k=k), '*', tj)
add('L1.9.TARIF_JAM_HARIAN', '', '*', 35000)
for t in T: add('L1.9.IMBALAN_KERJA', '', t, 60 * J)
add('L1.9.BAYAR_PESANGON', '', '2027-02', 90 * J); add('L1.9.UKUR_ULANG', '', '2027-03', 30 * J)
D = 'd=keuangan dan umum'
for g, v in (('SEWA_KANTOR', 120 * J), ('UTIL_KANTOR', 35 * J), ('PROFESIONAL', 450 * J), ('ATK', 15 * J), ('TI', 120 * J), ('KOMUNIKASI', 30 * J),
             ('PERJALANAN', 60 * J), ('IZIN', 80 * J), ('ASURANSI', 25 * J), ('BANK', 20 * J)):
    add(f'L1.10.{g}_DASAR', D, '*', v)
for t in T: add('L1.18.BIAYA_BERSAMA', '', t, 500 * J)
add('L1.12.PROVISI_BEBAN', '', '2027-02', 150 * J); add('L1.12.PROVISI_PAKAI', '', '2027-03', 60 * J)   # klaim warga sekitar jalur air pendingin
add('L1.15.LAIN_LAIN', '', '2027-02', 35 * J)
for t in T: add('L1.15.PDPT_BUNGA', '', t, 180 * J)
# kanal: pembeli tunggal. Tanpa komisi, promosi, ongkos kirim. Piutang 30 hari, CKPN kecil.
for c in C:
    add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', 1)
add('L1.14.DSO', ix(c=BELI), '*', 30); add('L1.14.CKPN_PCT', ix(c=BELI), '*', 0.002)
add('L1.13.PORSI_PPN_MASUKAN', '', '*', 1)
add('L1.14.DPO_BAHAN', '', '*', 30); add('L1.14.DPO_LAIN', '', '*', 30)
ASET = {  # tujuan, umur, nilai sisa, tgl, harga awal, akum awal (pembangkit utama ada di hak konsesi dan aset keuangan konsesi, bukan di sini)
    'fasilitas pendukung dan jaringan interkoneksi': ('PABRIK', 240, None, '2019-01', 120 * M9, 48 * M9),
    'peralatan bengkel dan laboratorium': ('PABRIK', 96, 400 * J, '2023-01', 8 * M9, 3900 * J),
    'sistem pemantauan emisi baru': ('PABRIK', 120, None, None, None, None),
    'kendaraan operasional': ('JUAL', 96, 150 * J, '2023-01', 1800 * J, 800 * J),
    'peralatan kantor': ('UMUM', 48, None, '2025-01', 2400 * J, 1200 * J)}
for a, (tj, um, ns, tg, ha, ak) in ASET.items():
    add('L1.11.TUJUAN', ix(a=a), '*', tj); add('L1.11.UMUR', ix(a=a), '*', um)
    if ns: add('L1.11.NILAI_SISA', ix(a=a), '*', ns)
    if tg: add('L1.11.TGL', ix(a=a), '*', tg); add('L1.11.HARGA_AWAL', ix(a=a), '*', ha); add('L1.11.AKUM_AWAL', ix(a=a), '*', ak)
add('L1.11.CAPEX', ix(a='sistem pemantauan emisi baru'), '2027-01', 3600 * J); add('L1.11.CAPEX', ix(a='sistem pemantauan emisi baru'), '2027-02', 2400 * J)
add('L1.11.BULAN_SIAP', ix(a='sistem pemantauan emisi baru'), '*', '2027-03')
add('L1.11.BULAN_LEPAS', ix(a='kendaraan operasional'), '*', '2027-03'); add('L1.11.HASIL_JUAL', ix(a='kendaraan operasional'), '2027-03', 700 * J)
add('L1.12.PREPAID_BAYAR', '', '2027-01', 2400 * J)                   # premi asuransi kantor dan kendaraan setahun
for t in ('2027-02', '2027-03'): add('L1.12.BAYAR_SEWA', ix(l='alat angkat sewa'), t, 90 * J)
for f, jn, bg in (('kredit investasi', 'BERJANGKA', 0.095), ('rekening koran', 'REVOLVER', 0.11)):
    add('L1.12.JENIS', ix(f=f), '*', jn); add('L1.12.BUNGA_PCT', ix(f=f), '*', bg)
for t in T: add('L1.12.ANGSURAN', ix(f='kredit investasi'), t, 8 * M9)
add('L1.12.PLAFON', ix(f='rekening koran'), '*', 100 * M9); add('L1.12.KAS_MIN', '', '*', 30 * M9)
for t in T: add('L1.13.PPH25', '', t, 1500 * J); add('L1.13.KOREKSI', '', t, 120 * J)
for t, v in zip(T, (-2400 * J, -2450 * J, -2500 * J)): add('L1.13.PAJAK_TANGGUHAN_SALDO', '', t, v)
add('L1.13.BAYAR_PPH29', '', '2027-03', 2500 * J); add('L1.13.DIVIDEN', '', '2027-03', 10 * M9)
for t, v in zip(T, (46 * M9, 46 * M9, 47 * M9)): add('L1.12.KAS_DIBATASI_LAIN', '', t, v)   # rekening cadangan pembayaran utang, saldo akhir bulan

# ================================================================== aliran antar-engine: dispatch pembeli
# Februari: permintaan rendah (bulan pendek, musim hujan) dan overhaul terjadwal 3 hari -> di bawah minimum ambil-atau-bayar, utilisasi di bawah normal
KWH = (55 * J, 38 * J, 57 * J)                                            # kWh neto diminta pembeli
addb(K3 + 'KWH_DIMINTA', ix(p=LST, c=BELI), KWH)

# ================================================================== ENGINE E5 (perjanjian jual beli tenaga listrik) - lapis khusus lebih dahulu
add(K3 + 'KAP_KONTRAK_TERBUKTI', '', '*', 90)                           # MW
add(K3 + 'KAP_NETO_TERPASANG', '', '*', 92000)                          # kW
for t in TP: add(K3 + 'JAM_PER_HARI', ix(t=t), '*', 24)
add(K3 + 'UTIL_NORMAL', '', '*', 0.75)
add(K3 + 'TARIF_KAPASITAS_DASAR', ix(c=BELI), '*', 400000)              # Rp per MW-jam
add(K3 + 'TARIF_ENERGI_DASAR', ix(c=BELI), '*', 780)                    # Rp per kWh
addb(K3 + 'ESKALASI_TARIF', '', (0.015, 0, 0))                          # indeks tahunan berlaku Januari
add(K3 + 'PORSI_BAHAN_BAKAR_TARIF', '', '*', 0.75)
addb(K3 + 'ESKALASI_BAHAN_BAKAR', '', (0, 0, 0.03))                     # indeks bahan bakar naik 3% Maret
add(K3 + 'TOP_KWH_MINIMUM', ix(c=BELI), '*', 40 * J)
addb(K3 + 'DENDA_KETERSEDIAAN_PCT', ix(c=BELI), (0, 0, 0.01))           # Maret: derating 5 MW di bawah ketersediaan perjanjian
add(K3 + 'SENGKETA_PCT', ix(t=ENR, c=BELI), '*', 0.004)
add(K3 + 'HARI_BELUM_BERNOTA', ix(c=BELI), '*', 10)
addb(K3 + 'MW_TUTUP_OVERHAUL', ix(t=KAP), (None, None, 5))
addb(K3 + 'MW_TUTUP_OVERHAUL', ix(t=ENR), (None, None, 5000))
addb(K3 + 'HARI_HENTI_OVERHAUL', ix(t=KAP), (None, 3, None))            # hanya di jenis kapasitas kontrak (unit sama), lihat catatan registry
add(K3 + 'PORSI_BERSAMA_E5', '', '*', 0.15)
add(K3 + 'MODE_AKUNTANSI', ix(o=PPA), '*', 'CAMPURAN')
add(K3 + 'PORSI_JAMINAN', ix(o=PPA), '*', 0.6)
addb(K3 + 'BIAYA_KONSTRUKSI_EPC', ix(o=PPA), (9 * M9, 6 * M9, 12 * M9))  # sistem pengolahan air dan penanganan bahan bakar tambahan
add(K3 + 'MARGIN_KONSTRUKSI', ix(o=PPA), '*', 0.05)
add(K3 + 'PORSI_KANAL_KONSTRUKSI', ix(c=KONS if KANAL_KONSTRUKSI else BELI), '*', 1)
add(K3 + 'HARI_UTANG_KONTRAKTOR', '', '*', 45)
add(K3 + 'TARIF_BUNGA_KAPITAL', ix(o=PPA), '*', 0.02)
add(K3 + 'PORSI_ENERGI_PERJANJIAN', ix(o=PPA), '*', 1)
SISA0 = 15800 * J                                                  # kWh sisa masa perjanjian awal Januari
sisa = [SISA0, SISA0 - KWH[0], SISA0 - KWH[0] - KWH[1]]
addb(K3 + 'SISA_ENERGI_PROYEKSI', ix(o=PPA), sisa)
add(K3 + 'PORSI_GARIS_LURUS_HAK', ix(o=PPA), '*', 0.25)
addb(K3 + 'SISA_BULAN_PERJANJIAN', ix(o=PPA), (288, 287, 286))
add(K3 + 'SUKU_BUNGA_IMPLISIT', ix(o=PPA), '*', 0.105)
add(K3 + 'ECL_PCT', '', '*', 0.003)
# engine E5: hanya sel tanpa pengisi lapis khusus (kantor penagihan dan pengelolaan perjanjian)
for t in TP: add(E5 + 'BASIS_UPAH', ix(t=t), '*', 'BULANAN')
add(E5 + 'JAM_ORANG_UNIT', ix(t=KAP), '*', 0.0012); add(E5 + 'JAM_ORANG_UNIT', ix(t=ENR), '*', 0.000008)
add(E5 + 'JAM_ALAT_UNIT', ix(t=KAP), '*', 0.0005); add(E5 + 'JAM_ALAT_UNIT', ix(t=ENR), '*', 0.000004)
add(E5 + 'LUAS_UNIT', ix(t=KAP), '*', 2); add(E5 + 'LUAS_UNIT', ix(t=ENR), '*', 0.002)
add(E5 + 'JAM_ORANG_HARI', '', '*', 8)
add(E5 + 'RESEP_UNIT', ix(t=ENR, m=M5), '*', 0.00002); add(E5 + 'HARGA_LOKAL', ix(m=M5), '*', 25000); add(E5 + 'DIO_BAHAN', ix(m=M5), '*', 30)
add(E5 + 'ENERGI_UNIT', ix(t=KAP, j=J5), '*', 0.5); add(E5 + 'HARGA_ENERGI', ix(j=J5), '*', 1500)
for g, v in {'LISTRIK': 30 * J, 'AIR': 8 * J, 'PEML_ALAT': 25 * J, 'PEML_BANG': 15 * J, 'KEBERSIHAN': 20 * J, 'MUTU': 12 * J, 'ASURANSI': 10 * J}.items():
    add(E5 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in {'LISTRIK': 40000, 'AIR': 0.05, 'PEML_ALAT': 60000}.items(): add(E5 + f'POOL_{g}_TARIF', '', '*', v)   # listrik, alat per jam alat; air per unit terjual
for g, v in {'SDM tidak langsung': 0.1, 'listrik kantor': 0.4, 'pemeliharaan perangkat': 0.3}.items(): add(E5 + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ================================================================== ENGINE E3 (pembangkitan) - lapis khusus lebih dahulu
add(K3 + 'LINI_UNIT', ix(s=UNIT), '*', 2)
add(K3 + 'KAP_JAM_UNIT', ix(s=UNIT), '*', 50000)                         # kWh bruto per jam per unit
add(K3 + 'JAM_SHIFT_OPS', ix(s=UNIT), '*', 8); add(K3 + 'SHIFT_OPS', ix(s=UNIT), '*', 3)
add(K3 + 'HENTI_PAKSA_PCT', ix(s=UNIT), '*', 0.02)
add(K3 + 'PEMAKAIAN_SENDIRI_PCT', ix(p=LST, s=UNIT), '*', 0.08)
add(K3 + 'HEAT_RATE_BRUTO', ix(p=LST), '*', 0.0100)                      # MMBtu per kWh bruto
add(K3 + 'PAKAI_PENOLONG', ix(p=LST), '*', 0.0004)                       # kg per kWh bruto
add(K3 + 'ORANG_PER_UNIT_SHIFT', ix(s=UNIT), '*', 6)
add(K3 + 'BASIS_UPAH_PEMBANGKIT', ix(s=UNIT), '*', 'BULANAN')
add(K3 + 'JAM_MESIN_PER_KWH', ix(p=LST, s=UNIT), '*', F(1, 50000))
addb(K3 + 'HARGA_KONTRAK_BAHAN', ix(m=BBU), (55000, 55000, 56650)); add(K3 + 'HARGA_KONTRAK_BAHAN', ix(m=KIM), '*', 12000)
add(K3 + 'POTONGAN_MUTU_PCT', ix(m=BBU), '*', 0.01)
add(K3 + 'HARI_STOK_BAHAN', ix(m=BBU), '*', 15); add(K3 + 'HARI_STOK_BAHAN', ix(m=KIM), '*', 30)
add(K3 + 'SUSUT_OPNAME_PCT', ix(m=BBU), '*', 0.005)
add(K3 + 'KAP_NORMAL_PEMBANGKIT', '', '*', 0.80)
add(K3 + 'MIN_BELI_BAHAN_BAKAR', '', '*', 540000)                        # MMBtu per bulan ambil-atau-bayar
add(K3 + 'HARI_BAYAR_TOP', '', '*', 30)
add(K3 + 'PEML_MESIN_KONTRAK', '', '*', 2500 * J); add(K3 + 'PEML_BANGUNAN', '', '*', 300 * J); add(K3 + 'AIR_UTILITAS', '', '*', 400 * J)
add(K3 + 'KEAMANAN_PEMBANGKIT', '', '*', 350 * J); add(K3 + 'PEMANTAUAN_EMISI', '', '*', 250 * J); add(K3 + 'ASURANSI_PEMBANGKIT', '', '*', 1200 * J)
add(K3 + 'KOMPONEN_UTAMA_DIGANTI', '', '2027-02', 9 * M9)                # komponen utama diganti saat overhaul Februari
addb(K3 + 'SISA_UMUR_KOMPONEN', '', (36, 35, 34))                   # sisa umur termasuk bulan ini
add(K3 + 'PENGHAPUSAN_KOMPONEN', '', '2027-02', 2500 * J)                # nilai tercatat komponen lama
add(K3 + 'ESTIMASI_BONGKAR_NK', '', '*', 31500 * J)
addb(K3 + 'SISA_BULAN_UMUR_PEMBANGKIT', '', (300, 299, 298))
add(K3 + 'DISKONTO_BONGKAR', '', '*', 0.07)
add(K3 + 'BONGKAR_DIBAYAR', '', '2027-03', 80 * J)                       # pembongkaran tangki lama
add(K3 + 'PORSI_BERSAMA_E3', '', '*', 0.85)
# engine E3: hanya sel tanpa pengisi lapis khusus
add(E3 + 'JAM_ORANG_UNIT', ix(p=LST, s=UNIT), '*', 0.00012)
add(E3 + 'LUAS_PRODUK', ix(p=LST), '*', 1)
# abu sisa pembakaran: 0,05 kg per kWh bruto (ton per kWh), dijual dengan biaya angkut; tanpa produk ikutan HARGA_RATA_IKUTAN bagi nol di jalur beban pokok
add(E3 + 'KOEF_IKUTAN', ix(p=LST, b=ABU, s=UNIT), '*', 0.00005)
add(E3 + 'HARGA_IKUTAN', ix(b=ABU), '*', 60000); add(E3 + 'BIAYA_IKUTAN_PCT', ix(b=ABU), '*', 0.3); add(E3 + 'DIO_IKUTAN', ix(b=ABU), '*', 10)
add(E3 + 'ENERGI_UNIT', ix(p=LST, s=UNIT, j=AIRP), '*', 0.0015); add(E3 + 'HARGA_ENERGI', ix(j=AIRP), '*', 6000)   # m3 air baku per kWh bruto
for g, v in {'LISTRIK': 150000, 'AIR': 50000, 'PEML_MESIN': 1500000}.items(): add(E3 + f'POOL_{g}_TARIF', '', '*', v)   # per jam mesin (unit-jam)
for g, v in {'SDM tidak langsung': 0.1, 'air dan utilitas': 0.5, 'pemeliharaan mesin': 0.3, 'pemantauan emisi dan laboratorium': 0.2}.items():
    add(E3 + 'POOL_VAR_PCT', ix(g=g), '*', v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo awal dan neraca saldo pembuka 31 Des 2026
SA = []
def sa(id_, idx, v): SA.append([id_, idx, num(v)])
sa('L1.15.KAS', '', 60 * M9)
for c in C:
    p = 56 * M9 if c == BELI else 0
    sa('L1.14.PIUTANG', ix(c=c), p); sa('L1.14.CKPN_SALDO', ix(c=c), F(p) * F('0.002'))
STOK3 = {BBU: (290000, 290000 * 54450), KIM: (24000, 24000 * 12000)}
for m, (u, v) in STOK3.items(): sa(E3 + 'STOK_UNIT', ix(m=m), u); sa(E3 + 'SALDO_BAHAN', ix(m=m), v)
sa(E3 + 'STOK_IKUTAN_UNIT', ix(b=ABU), 900); sa(E3 + 'SALDO_IKUTAN', ix(b=ABU), 900 * 42000)
sa(E3 + 'SALDO_WIP', ix(p=LST), 0); sa(E3 + 'STOK_JADI_UNIT', ix(p=LST), 0); sa(E3 + 'SALDO_JADI', ix(p=LST), 0)
sa(E3 + 'SALDO_ASET_LAIN', '', 24 * M9); sa(E3 + 'SALDO_PROVISI_LAIN', '', 30 * M9); sa(E3 + 'SALDO_UTANG_ROYALTI', '', 0)
sa(E5 + 'STOK_UNIT', ix(m=M5), 1100); sa(E5 + 'SALDO_BAHAN', ix(m=M5), 1100 * 25000)
for c in C:
    sa(E5 + 'ASET_KONTRAK', ix(c=c), 16800 * J if c == BELI else 0); sa(E5 + 'SALDO_MUKA', ix(c=c), 0); sa(E5 + 'SALDO_DEPOSIT', ix(c=c), 0)
KON = {  # hak, piutang konsesi, utang kontraktor
    PPA: (950 * M9, 1650 * M9, 14 * M9)}
for o, (hk, pk, ut) in KON.items():
    for id_, v in (('SALDO_HAK', hk), ('SALDO_PIUT_KONS', pk), ('UTANG_KONTRAKTOR', ut), ('SALDO_UTANG_BAGI', 0), ('SALDO_LIAB_KONS', 0), ('SALDO_PROVISI', 0),
                   ('SALDO_PIUT_KOMP', 0)):
        sa(E5 + id_, ix(o=o), v)
for a, (tj, um, ns, tg, ha, akm) in ASET.items():
    sa('L1.11.HARGA', ix(a=a), ha or 0); sa('L1.11.AKUM', ix(a=a), akm or 0); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), 1500 * M9); sa('L1.12.PINJAMAN', ix(f='rekening koran'), 0)
sa('L1.12.ROU', ix(l='alat angkat sewa'), 0); sa('L1.12.LIAB_SEWA', ix(l='alat angkat sewa'), 0)
sa('L1.12.KAS_DIBATASI_LAIN', '', 45 * M9)
sa('L1.12.PREPAID_SALDO', '', 400 * J); sa('L1.12.AKRUAL', '', 3 * M9); sa('L1.12.PROVISI', '', 300 * J)
sa('L1.14.UTANG_BAHAN', '', 34 * M9); sa('L1.14.UTANG_LAIN', '', 4500 * J)
for k, (hc, gp, tj) in SDM.items():
    du = gp + tj
    sa('L1.9.UTANG_GAJI', ix(k=k), round(hc * du * F(4, 31))); sa('L1.9.UTANG_BPJS', ix(k=k), round(hc * du * F(11, 100) * F(12, 31)))
    sa('L1.9.UTANG_THR', ix(k=k), round(hc * du * F(9, 12))); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', 6 * M9)
sa('L1.13.SALDO_PPN', '', 2500 * J); sa('L1.13.UTANG_PPH', '', 2500 * J); sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', -2350 * J)
sa('L1.13.MODAL', '', 700 * M9); sa('L1.13.AKUM_OCI', '', 0)
NAMA_IK = {r['nama']: r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}['Persediaan produk ikutan']
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E3 + 'SALDO_BAHAN': 'PERS_BAHAN', E3 + 'SALDO_WIP': 'PERS_WIP',
         E3 + 'SALDO_JADI': 'PERS_JADI', E3 + 'SALDO_IKUTAN': NAMA_IK, E5 + 'SALDO_BAHAN': 'PERS_BAHAN', E5 + 'ASET_KONTRAK': 'K5_ASET_KONTRAK', E5 + 'SALDO_MUKA': 'UM_JUAL',
         E5 + 'SALDO_DEPOSIT': 'K5_JAMINAN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.11.ADP': 'ADP', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.12.ROU': 'ROU', 'L1.12.LIAB_SEWA': 'LIAB_SEWA',
         'L1.12.KAS_DIBATASI_LAIN': 'KAS_DIBATASI_LAIN', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN', 'L1.9.UTANG_GAJI': 'UTANG_GAJI',
         'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN', 'L1.13.MODAL': 'MODAL',
         'L1.13.AKUM_OCI': 'AKUM_OCI', 'L1.13.SALDO_LABA': 'SALDO_LABA'}
NAMA = {r['nama']: r['kunci'] for r in rd(OUT + '/AKUN-TB.csv')}
PSA = {r['id']: r['akun_penampung'] for r in rd(OUT + '/POS-SALDO.csv')}
for i in (E3 + 'SALDO_ASET_LAIN', E3 + 'SALDO_PROVISI_LAIN', E3 + 'SALDO_UTANG_ROYALTI', E5 + 'SALDO_HAK', E5 + 'SALDO_PIUT_KONS', E5 + 'UTANG_KONTRAKTOR',
          E5 + 'SALDO_UTANG_BAGI', E5 + 'SALDO_LIAB_KONS', E5 + 'SALDO_PROVISI', E5 + 'SALDO_PIUT_KOMP'):
    mapsa[i] = NAMA[PSA[i][3:]]                                           # akun penampung menurut POS-SALDO
JENIS = {r['kunci']: r['jenis'] for r in rd(OUT + '/AKUN-TB.csv')}
KREDIT = {a for a in set(mapsa.values()) if JENIS.get(a) in ('liabilitas', 'ekuitas')} | {'CKPN', 'AKUM'}
KUANTITAS = {E3 + 'STOK_UNIT', E3 + 'STOK_JADI_UNIT', E3 + 'STOK_IKUTAN_UNIT', E5 + 'STOK_UNIT'}
TB0d = {}
for id_, idx, v in SA:
    if id_ in KUANTITAS: continue
    a = mapsa[id_]; TB0d[a] = TB0d.get(a, F(0)) + (-F(v) if a in KREDIT else F(v))
laba = sum(TB0d.values())                         # saldo laba pembuka = penyeimbang (kredit)
assert laba > 0, laba
sa('L1.13.SALDO_LABA', '', laba); TB0d['SALDO_LABA'] = -laba
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
TB0 = [(a, v) for a, v in TB0d.items() if v != 0]
assert sum(v for _, v in TB0) == 0
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ------------------------------------------------------------------ pemeriksaan berkas
di = {r['id']: r for r in rd(OUT + '/DAFTAR-INPUT.csv')}
reg = {}
for f in os.listdir(OUT + '/paket'):
    if f.startswith('registry'): reg.update({r['id']: r for r in rd(OUT + '/paket/' + f)})
diisi_l3 = {}                                       # sel engine -> anggota tetap pada selektor masuk_ke (kosong = semua sel)
for r in reg.values():
    if r['lapis'] == '3' and r['masuk_ke'] and r['tipe'] != 'DIMENSI':
        tuju, _, sel = r['masuk_ke'].partition('[')
        diisi_l3.setdefault(tuju, []).append({kv.split('=')[0]: kv.split('=')[1] for kv in sel.rstrip(']').split(',') if '=' in kv})
lk_ang = {}
for d, lk, a, _ in ang: lk_ang.setdefault(d, {}).setdefault(lk, set()).add(a)
L3_E3 = {'HENTI_PAKSA_PCT', 'PEMAKAIAN_SENDIRI_PCT', 'HARGA_KONTRAK_BAHAN', 'POTONGAN_MUTU_PCT', 'MIN_BELI_BAHAN_BAKAR', 'SISA_UMUR_KOMPONEN',
         'PENGHAPUSAN_KOMPONEN', 'ESTIMASI_BONGKAR_NK', 'SISA_BULAN_UMUR_PEMBANGKIT', 'DISKONTO_BONGKAR'}
def lingkup(i):                                     # lingkup baris isian: engine baris L2, engine tujuan masuk_ke atau pemakai untuk L3, selain itu L1
    if i.startswith('L2.E'): return i.split('.')[1]
    if i.startswith(K3):
        mk = reg[i]['masuk_ke']
        if mk: return mk.split('.')[1]
        return 'E3' if i[len(K3):] in L3_E3 else 'E5'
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
