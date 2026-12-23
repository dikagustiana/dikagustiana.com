# Menulis masukan REKAAN PRD-59 (hutan tanaman industri dengan pembibitan dan pabrik chip rekaan, dua engine), tiga bulan BP Jan-Mar 2027.
#   engine E4 (kohort biologis): kebun - blok tanam muda (tanaman 2027, ditanam bertahap Jan-Mar), blok tanam menengah (2-4 tahun),
#                                blok tanam siap tebang (daur 6 tahun, ditebang bertahap); hasil kayu bulat (m3) ke pabrik chip sendiri
#                                atau ke pembeli log pihak ketiga. Aset biologis menengah dan siap tebang diukur pada nilai wajar.
#   engine E3 (konversi rendemen): pembibitan (bibit siap tanam, dijual ke kebun sendiri) dan pabrik chip (chip kayu, ton kering,
#                                ke pabrik pulp); kulit kayu dan limbah sebagai produk ikutan; royalti pungutan hasil hutan dan
#                                jalan hutan (aset tetap kelolaan engine, deplesi) lewat blok pilihan ASET_LAIN.
# Aliran antar-engine (rumus lapis khusus): (1) bibit E3 -> kebun E4 pada biaya per bibit bulan lalu (VOL_BIBIT = pohon ditanam,
#   HARGA_BIBIT = AWAL(HPP_UNIT bibit)); (2) kayu bulat E4 -> pabrik chip E3 pada harga pokok (HARGA_TRANSFER_KAYU = HPP_KG);
#   keduanya dieliminasi lewat L2.IF.PDPT_INTERNAL (PORSI_INTERNAL kanal internal = 1); (3) pungutan hasil hutan dihitung dari volume
#   tebang E4 dan dibebankan di E3; (4) biaya bersama lapis umum dibagi 85% kebun, 15% pabrik; (5) kanal lapis umum = gabungan.
# Kuantitas kayu transfer tidak ditautkan registry (hanya CEK_TRANSFER_KAYU): porsi kanal pabrik chip sendiri di E4 dihitung dari
#   pembelian kayu E3 (BELI_UNIT) dibagi JUAL_P E4 dari jalan mesin sementara di akhir berkas, presisi Decimal 34 digit (pola PRD-08).
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan, seperti PRD-04 dan PRD-08).
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re, subprocess, decimal
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-59'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E3, E4 = 'L3.PRD59.', 'L2.E3.', 'L2.E4.'

# ------------------------------------------------------------------ anggota
H = ['blok tanam muda', 'blok tanam menengah', 'blok tanam siap tebang']
S4 = ['hamparan tanam dan pemeliharaan', 'hamparan tebang']
M4 = ['pupuk', 'herbisida dan pestisida']
P4 = ['kayu bulat hasil tebang']
C4 = ['pabrik chip sendiri', 'pembeli log pihak ketiga']
G4 = ['SDM tidak langsung', 'staf kebun', 'penyusutan kebun dan pabrik', 'listrik dan air kebun', 'pemeliharaan jalan dan alat kebun',
      'perlindungan hutan', 'kamp dan logistik', 'inventarisasi dan plot ukur', 'asuransi tanaman']        # urutan SUSUN_g E4
S3 = ['pembibitan', 'pengolahan log menjadi chip']
P3 = ['bibit siap tanam', 'chip kayu']
C3 = ['kebun tanam sendiri', 'pabrik pulp dan pembeli chip']
M3 = ['media tanam dan bahan bibit', 'kayu bulat kebun sendiri', 'jasa angkut dan penimbunan kayu', 'bahan penolong pabrik chip']
J3 = ['listrik dan solar pabrik chip']
B3 = ['kulit kayu dan limbah']
G3 = ['SDM tidak langsung', 'staf pabrik', 'penyusutan kebun dan pabrik', 'listrik pabrik', 'air dan utilitas', 'pemeliharaan alat',
      'pemeliharaan bangunan', 'rumah tangga, izin, dan keamanan', 'mutu dan uji kadar air', 'asuransi pabrik']   # urutan SUSUN_g E3
CL1 = C3 + C4                                                                                           # kanal lapis umum: gabungan
MUDA, MENENGAH, SIAP = H
HT, HB = S4
KAYU = P4[0]
PCHIP, PLOG = C4
BIBIT, CHIP = P3
KEBUN, PULP = C3
MEDIA, KBULAT, ANGKUT, PENOLONG = M3
SEMAI, OLAH = S3
KULIT = B3[0]
GANTI = {'mesin proses utama': 'mesin chipper dan konveyor', 'pengering baru': 'alat berat kebun baru',
         'kendaraan distribusi': 'truk pengangkut chip', 'gudang barang jadi': 'lapangan penimbunan sewaan'}   # anggota lapis umum PRD-01 dinamai ulang
ASET_BARU = 'bangunan pembibitan dan pabrik chip'

# ================================================================== ENGINE E4: kebun (pohon = ekor, volume m3 = kg)
# Musim hujan: Februari tebang dikurangi (jalan basah), penanaman berjalan Januari-Maret pada lahan bekas tebang.
POKOK_HA = {MUDA: 1111, MENENGAH: 1111, SIAP: 1111}                                  # jarak tanam 3 x 3 m
LUAS_BLOK = {MUDA: [60, 105, 175], MENENGAH: [3000] * 3, SIAP: [1500, 1440, 1405]}     # ha per bulan
LUAS_TANAM = {MUDA: [60, 45, 70]}                                                     # ha ditanam (lahan bekas tebang)
SULAM = {MUDA: .05}
UMUR_TANAM = {MUDA: 120}; BOBOT_AWAL = {MUDA: .0003}                                  # umur bibit saat tanam; m3 per pohon
HAMPARAN_BLOK = {MUDA: HT, MENENGAH: HT, SIAP: HB}
AFKIR_BIBIT = {MUDA: .03}
MORT = {MUDA: [.01, .008, .01], MENENGAH: [.002, .002, .002], SIAP: [.002, .002, .002]}
JARANG = {MENENGAH: [0, .01, 0]}                                                       # penjarangan Februari
PANEN = {SIAP: [.04, .032, .05]}
UMUR_DAUR = {h: 2190 for h in H}
RIAP = {MUDA: .00001, MENENGAH: .0001, SIAP: .00007}                                 # m3 per pohon per hari
SUSUT_TEBANG = .05
JUAL_JARANG = {MENENGAH: .6}; HARGA_JARANG = {MENENGAH: 250000}
DOSIS_TAHUN = {(MUDA, 'pupuk'): .25, (MENENGAH, 'pupuk'): .1, (MUDA, 'herbisida dan pestisida'): .02, (MENENGAH, 'herbisida dan pestisida'): .01,
               (SIAP, 'herbisida dan pestisida'): .003}                               # kg per pohon per tahun
DOSIS_TANAM = {(MUDA, 'pupuk'): .15, (MUDA, 'herbisida dan pestisida'): .005}
HARGA_PUPUK, HARGA_HERBISIDA = [6500, 6500, 6800], 85000
DIO_BAHAN4 = {'pupuk': 20, 'herbisida dan pestisida': 30}; SELISIH4 = {'pupuk': .02}
HK_HA = {MUDA: 60, MENENGAH: 20, SIAP: 8}; JAM_PER_HK = 7
JML_HAMPARAN = {HT: 10, HB: 4}; POHON_HAMPARAN = {HT: 350000, HB: 380000}; PEKERJA = {HT: 22, HB: 10}; JAM_HAMPARAN = {HT: 7, HB: 7}
HARI_KOSONG = {HB: [0, 2, 0]}
TARIF_BORONG4 = {HT: .4, HB: 14}                                                     # Rp per pohon-hari
HC_HARIAN4 = 20
POOL4_L3 = dict(LINDUNG_HUTAN=120000000, UKUR_PLOT=25000000, ASURANSI_TANAMAN=30000000, KAMP_LOGISTIK=90000000)
POOL4_DASAR = {'LISTRIK': 10000000, 'PEML_KDG': 80000000}
POOL4_TARIF = {'LISTRIK': .05, 'SANITASI': .3}
POOL4_VAR = {'SDM tidak langsung': .2, 'pemeliharaan jalan dan alat kebun': .3, 'perlindungan hutan': .2}
KAP_NORMAL4 = .85
HARGA_WAJAR = {MUDA: 300000, MENENGAH: 400000, SIAP: 420000}; BIAYA_JUAL_NW = {MUDA: .35, MENENGAH: .3, SIAP: .3}
PORSI_NW = {MENENGAH: 1, SIAP: 1}                                                     # muda: biaya akumulasi (nilai wajar belum andal)
DIO_KAYU, SUSUT_KAYU = 5, .01
HARGA_LOG = [620000, 620000, 640000]; POTONGAN_LOG, RETUR_LOG = .02, .005
PORSI_BERSAMA4 = .85
LUAS_IZIN = 6000
KLAIM_ASURANSI = .6

# ================================================================== ENGINE E3: pembibitan (bibit) dan pabrik chip (ton kering)
VOL_CHIP = [4200, 2600, 4600]; HARGA_CHIP = [1550000, 1550000, 1600000]; POTONGAN_CHIP, RETUR_CHIP = .015, .003
REND_BIBIT, REND_CHIP, KOEF_KULIT = .85, .88, .08
HARGA_KULIT = 150000; BIAYA_IKUTAN = .1; DIO_IKUTAN = 5
RESEP_MEDIA, HARGA_MEDIA = 1, 380
RESEP_LOG, HARGA_ANGKUT = 2, 80000                                                  # m3 kayu bulat per ton masuk; Rp per m3
RESEP_PENOLONG, HARGA_PENOLONG = 1, 12000
REFAKSI_KAYU = .02
SELISIH3 = {MEDIA: .02, PENOLONG: .01}
DIO_BAHAN3 = {MEDIA: 30, KBULAT: 3, ANGKUT: 0, PENOLONG: 20}
LINI3 = {SEMAI: 1, OLAH: 1}; SHIFT3 = {SEMAI: 1, OLAH: 2}; JAMSHIFT3 = {SEMAI: 7, OLAH: 7.5}; HENTI3 = {SEMAI: .05, OLAH: .1}
KAP3 = {SEMAI: 2000, OLAH: 20}; ORANG3 = {SEMAI: 30, OLAH: 12}
JM3 = {(BIBIT, SEMAI): .0004, (CHIP, OLAH): .07}; JO3 = {(BIBIT, SEMAI): .005, (CHIP, OLAH): .6}
BASIS3 = {SEMAI: 'BULANAN', OLAH: 'JAM'}; BORONG3 = {}
TIDAK_LEWAT3 = [(BIBIT, OLAH), (CHIP, SEMAI)]                                     # rute: tahap yang tidak dilalui produk
SHIFT_CAD3 = {OLAH: 1}; BIAYA_SHIFT3 = {OLAH: 45000000}
HC_HARIAN3 = 10
LISTRIK_UNIT, HARGA_ENERGI_CHIP = 45, 1600
POOL3_L3 = dict(LISTRIK_PABRIK=60000000, PEML_ALAT_CHIP=70000000, IURAN_IZIN=85000000, KEAMANAN_PABRIK=35000000, MUTU_UKUR=8000000,
                ASURANSI_PABRIK=12000000)
POOL3_DASAR = {'AIR': 8000000, 'PEML_BANG': 10000000}
POOL3_TARIF = {'LISTRIK': 50000, 'AIR': 5000, 'PEML_MESIN': 60000}
POOL3_VAR = {'SDM tidak langsung': .2, 'listrik pabrik': .5, 'pemeliharaan alat': .4, 'mutu dan uji kadar air': .3}
LUAS3 = {BIBIT: 6000, CHIP: 12000}
KAP_NORMAL3 = .85
DIO_PRODUK = {BIBIT: 30, CHIP: 7}; AFKIR_NURSERY = {BIBIT: .03}; HARI_WIP = {BIBIT: 20, CHIP: 1}
PORSI_BERSAMA3 = .15
TARIF_PUNGUTAN, HARI_BAYAR_PUNGUTAN = 12000, 30
JALAN_CAPEX = [300000000, 150000000, 400000000]; SISA_UMUR_JALAN = [90, 89, 88]   # sisa umur termasuk bulan ini
PORSI_TRANSFER = ['0.85', '0.85', '0.85']                                            # sementara; dihitung ulang di akhir berkas

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
KK_ = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
L1_UBAH = {
 ('L1.9.TARIF_JAM_HARIAN', ''): 21000,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 285, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 3100000, ('L1.9.TUNJANGAN', 'k=LANGSUNG'): 250000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 25, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 3800000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 15, ('L1.9.GAJI_POKOK', 'k=STAF_PABRIK'): 8000000,
 ('L1.9.HC_DASAR', 'k=JUAL'): 5, ('L1.9.GAJI_POKOK', 'k=JUAL'): 6500000, ('L1.9.HC_DASAR', 'k=UMUM'): 12, ('L1.9.GAJI_POKOK', 'k=UMUM'): 9500000,
 ('L1.9.IMBALAN_KERJA', ''): 15000000, ('L1.9.BAYAR_PESANGON', ''): 20000000,
 ('L1.8.PROMOSI_DASAR', ''): 5000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 20000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 40000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 4000000,
 ('L1.11.HARGA_AWAL', 'a=mesin chipper dan konveyor'): 12000000000, ('L1.11.AKUM_AWAL', 'a=mesin chipper dan konveyor'): 4800000000,
 ('L1.11.UMUR', 'a=alat berat kebun baru'): 96, ('L1.11.NILAI_SISA', 'a=alat berat kebun baru'): 150000000,
 ('L1.11.HARGA_AWAL', 'a=truk pengangkut chip'): 1500000000, ('L1.11.AKUM_AWAL', 'a=truk pengangkut chip'): 600000000,
 ('L1.11.NILAI_SISA', 'a=truk pengangkut chip'): 150000000, ('L1.11.HASIL_JUAL', 'a=truk pengangkut chip'): 800000000,
 ('L1.11.HARGA_AWAL', 'a=peralatan kantor'): 150000000, ('L1.11.AKUM_AWAL', 'a=peralatan kantor'): 75000000,
 ('L1.12.BAYAR_SEWA', 'l=lapangan penimbunan sewaan'): 45000000, ('L1.12.PREPAID_BAYAR', ''): 90000000,
 ('L1.12.BUNGA_PCT', 'f=kredit investasi'): .105, ('L1.12.BUNGA_PCT', 'f=rekening koran'): .125,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 250000000, ('L1.12.PLAFON', 'f=rekening koran'): 8000000000, ('L1.12.KAS_MIN', ''): 2000000000,
 ('L1.13.PORSI_PPN_MASUKAN', ''): .6,
 ('L1.13.PPH25', ''): 250000000, ('L1.13.KOREKSI', ''): 10000000, ('L1.15.PDPT_BUNGA', ''): 2500000, ('L1.15.LAIN_LAIN', ''): 4000000,
 ('L1.13.DIVIDEN', ''): 3000000000, ('L1.14.DPO_BAHAN', ''): 30,
}
L1_CAPEX = {'2027-01': 1200000000, '2027-02': 600000000}            # alat berat kebun baru
ASET_BARU_ISI = dict(TUJUAN='PABRIK', UMUR=240, TGL='2019-01', HARGA_AWAL=8000000000, AKUM_AWAL=3200000000)
KANAL_L1 = {  # per kanal: kirim per unit, komisi, listing per bulan, CKPN, DSO, porsi kena PPN (kanal internal: tidak diisi)
 PULP: (65000, 0, 0, .005, 30, 1), PLOG: (15000, .01, 0, .01, 14, 1)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
POP0 = {MUDA: dict(POP=0, MASUK_KUM=0, KELUAR_KUM=0, UMUR=0, BOBOT=0, BIO=0),
        MENENGAH: dict(POP=3000000, MASUK_KUM=3500000, KELUAR_KUM=500000, UMUR=900, BOBOT=F(6, 100), BIO=48000000000),
        SIAP: dict(POP=1417500, MASUK_KUM=1750000, KELUAR_KUM=270000, UMUR=2190, BOBOT=F(19, 100), BIO=42000000000)}
STOK4 = {'pupuk': (45000, 45000 * 6500), 'herbisida dan pestisida': (900, 900 * 85000)}
HASIL0 = {KAYU: (2000, 2000 * 300000)}
STOK3 = {MEDIA: (100000, 100000 * 380), KBULAT: (800, 800 * 300000), ANGKUT: (0, 0), PENOLONG: (3000, 3000 * 12000)}
WIP3 = {BIBIT: 60000000, CHIP: 120000000}
FG3 = {BIBIT: (75000, 75000 * 1400), CHIP: (900, 900 * 1050000)}
HPP_UNIT0 = {BIBIT: 1400}                                                              # biaya per bibit Desember (dipakai AWAL harga bibit)
IK3 = {KULIT: (200, 200 * 135000)}
ASET_JALAN0 = 9000000000
UTANG_ROYALTI0 = 116000000
PIUTANG0 = {PULP: 6500000000, PLOG: 450000000}
O = dict(kas=4000000000, prepaid=60000000, akrual=120000000, utang_bahan=1900000000, utang_lain=500000000, imbalan=900000000, ppn=350000000,
         modal=40000000000, ki=15000000000, rk=2000000000,
         gaji={'LANGSUNG': 150000000, 'TIDAK_LANGSUNG': 15000000, 'STAF_PABRIK': 20000000, 'JUAL': 5000000, 'UMUM': 19000000},
         bpjs={'LANGSUNG': 36000000, 'TIDAK_LANGSUNG': 4000000, 'STAF_PABRIK': 5000000, 'JUAL': 1500000, 'UMUM': 5000000},
         thr={'LANGSUNG': 750000000, 'TIDAK_LANGSUNG': 80000000, 'STAF_PABRIK': 100000000, 'JUAL': 27000000, 'UMUM': 95000000})


# ================================================================== tulis
def num(v):
    if isinstance(v, str): return v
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
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [r.values() for r in csv.DictReader(open(ASAL + '/periode.csv'))])

ang = [['c', 'L1', c, ''] for c in CL1]
ang += [['h', 'E4', h, ''] for h in H] + [['s', 'E4', s, ''] for s in S4] + [['m', 'E4', m, ''] for m in M4] + [['p', 'E4', p, ''] for p in P4]
ang += [['c', 'E4', c, ''] for c in C4] + [['g', 'E4', g, ''] for g in G4]
ang += [['p', 'E3', p, ''] for p in P3] + [['c', 'E3', c, ''] for c in C3] + [['s', 'E3', s, f'L2.E3.BASIS_UPAH={BASIS3[s]}'] for s in S3]
ang += [['m', 'E3', m, ''] for m in M3] + [['b', 'E3', b, ''] for b in B3] + [['j', 'E3', j, ''] for j in J3] + [['g', 'E3', g, ''] for g in G3]
for r in csv.DictReader(open(ASAL + '/anggota.csv')):
    if r['dimensi'] in 'kudalf':
        ang.append([r['dimensi'], r['lingkup'], GANTI.get(r['anggota'], r['anggota']), r['atribut']])
        if r['anggota'] == 'mesin proses utama': ang.append(['a', 'L1', ASET_BARU, 'L1.11.TUJUAN=PABRIK'])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

IS = []
def add(i, x, per, v): IS.append([i, x, per, v if isinstance(v, str) and not re.fullmatch(r'-?\d+(\.\d+)?', v) else num(v)])
def addt(i, x, vs):
    if not isinstance(vs, list): vs = [vs] * len(T)
    if len(set(vs)) == 1: add(i, x, '*', vs[0])
    else:
        for t, v in zip(T, vs): add(i, x, t, v)

# lapis umum dari PRD-01: anggota dinamai ulang, besaran disesuaikan; baris berkanal ditulis ulang
for r in csv.DictReader(open(ASAL + '/isian.csv')):
    if not r['id'].startswith('L1.') or 'c=' in r['indeks']: continue
    x = ren(r['indeks']); k = (r['id'], x)
    if r['id'] == 'L1.11.CAPEX': continue
    add(r['id'], x, r['periode'], L1_UBAH.get(k, L1_UBAH.get((r['id'], ''), r['nilai']) if r['indeks'] == '' else L1_UBAH.get(k, r['nilai'])))
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=alat berat kebun baru', t, v)
for k, v in ASET_BARU_ISI.items(): add('L1.11.' + k, ix(a=ASET_BARU), '*', v)
for c, (kirim, kom, lst, ck, dso, ppn) in KANAL_L1.items():
    add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
    if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
    if lst:
        for t in T: add('L1.8.LISTING', ix(c=c), t, lst)
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

# ---------- E4 dan lapis khususnya: isi pada lapis paling khusus
for h in H:
    addt(K3 + 'LUAS_BLOK', ix(h=h), LUAS_BLOK[h]); add(K3 + 'POKOK_HA', ix(h=h), '*', POKOK_HA[h])
    if h in LUAS_TANAM:
        addt(K3 + 'LUAS_TANAM', ix(h=h), LUAS_TANAM[h]); add(K3 + 'SULAM_PCT', ix(h=h), '*', SULAM[h])
        add(K3 + 'UMUR_TANAM', ix(h=h), '*', UMUR_TANAM[h]); add(K3 + 'BOBOT_AWAL', ix(h=h), '*', BOBOT_AWAL[h])
        add(K3 + 'AFKIR_BIBIT_PCT', ix(h=h), '*', AFKIR_BIBIT[h])
        for m in M4:
            if (h, m) in DOSIS_TANAM: add(K3 + 'DOSIS_TANAM', ix(h=h, m=m), '*', DOSIS_TANAM[(h, m)])
    add(K3 + 'HAMPARAN_BLOK', ix(h=h), '*', HAMPARAN_BLOK[h])
    addt(K3 + 'MORT_POHON', ix(h=h), MORT[h])
    if h in JARANG: addt(K3 + 'PENJARANGAN', ix(h=h), JARANG[h])
    if h in PANEN: addt(K3 + 'PORSI_PANEN_BLOK', ix(h=h), PANEN[h])
    add(K3 + 'PORSI_BULAN_BLOK', ix(h=h), '*', .5); add(K3 + 'PORSI_KAPITAL_BLOK', ix(h=h), '*', 1)
    add(K3 + 'UMUR_DAUR', ix(h=h), '*', UMUR_DAUR[h]); add(K3 + 'RIAP_POHON', ix(h=h), '*', RIAP[h])
    if h in JUAL_JARANG: add(K3 + 'PORSI_JUAL_JARANG', ix(h=h), '*', JUAL_JARANG[h]); add(K3 + 'HARGA_JARANG', ix(h=h), '*', HARGA_JARANG[h])
    for m in M4:
        if (h, m) in DOSIS_TAHUN: add(K3 + 'DOSIS_TAHUN', ix(h=h, m=m), '*', DOSIS_TAHUN[(h, m)])
    add(K3 + 'HK_HA_TAHUN', ix(h=h), '*', HK_HA[h])
    add(K3 + 'HARGA_WAJAR', ix(h=h), '*', HARGA_WAJAR[h]); add(K3 + 'BIAYA_JUAL_NW', ix(h=h), '*', BIAYA_JUAL_NW[h])
    if h in PORSI_NW: add(K3 + 'PORSI_NW', ix(h=h), '*', PORSI_NW[h])
    add(E4 + 'BAURAN_HASIL', ix(h=h, p=KAYU), '*', 1)        # menutup biaya langsung bila porsi kapital < 1 (uji ubah)
add(K3 + 'SUSUT_TEBANG', ix(p=KAYU), '*', SUSUT_TEBANG)
add(K3 + 'LUAS_IZIN', '', '*', LUAS_IZIN); add(K3 + 'JAM_PER_HK', '', '*', JAM_PER_HK)
addt(K3 + 'HARGA_PUPUK', '', HARGA_PUPUK); add(K3 + 'HARGA_HERBISIDA', '', '*', HARGA_HERBISIDA)
for m, v in DIO_BAHAN4.items(): add(K3 + 'DIO_BAHAN_KEBUN', ix(m=m), '*', v)
for m, v in SELISIH4.items(): add(E4 + 'SELISIH_PAKAI', ix(m=m), '*', v)
for s in S4:
    add(K3 + 'JML_HAMPARAN', ix(s=s), '*', JML_HAMPARAN[s]); add(K3 + 'POHON_HAMPARAN', ix(s=s), '*', POHON_HAMPARAN[s])
    add(K3 + 'PEKERJA_HAMPARAN', ix(s=s), '*', PEKERJA[s]); add(K3 + 'JAM_ORANG_HAMPARAN', ix(s=s), '*', JAM_HAMPARAN[s])
    add(K3 + 'TARIF_BORONG', ix(s=s), '*', TARIF_BORONG4[s])
    if s in HARI_KOSONG: addt(E4 + 'HARI_KOSONG', ix(s=s), HARI_KOSONG[s])
add(E4 + 'HC_HARIAN', '', '*', HC_HARIAN4)
for k, v in POOL4_L3.items(): add(K3 + k, '', '*', v)
for g, v in POOL4_DASAR.items(): add(E4 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL4_TARIF.items(): add(E4 + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL4_VAR.items(): add(E4 + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(K3 + 'KAP_NORMAL_E4', '', '*', KAP_NORMAL4); add(K3 + 'PORSI_BERSAMA_E4', '', '*', PORSI_BERSAMA4)
add(K3 + 'DIO_KAYU', ix(p=KAYU), '*', DIO_KAYU); add(K3 + 'SUSUT_KAYU', ix(p=KAYU), '*', SUSUT_KAYU)
addt(K3 + 'HARGA_LOG_LUAR', ix(p=KAYU), HARGA_LOG); add(K3 + 'POTONGAN_MUTU_LOG', ix(p=KAYU), '*', POTONGAN_LOG)
add(K3 + 'RETUR_LOG', ix(p=KAYU), '*', RETUR_LOG)
for t, v in zip(T, PORSI_TRANSFER):
    add(K3 + 'PORSI_KANAL_KAYU', ix(p=KAYU, c=PCHIP), t, v); add(K3 + 'PORSI_KANAL_KAYU', ix(p=KAYU, c=PLOG), t, str(1 - decimal.Decimal(v)))
add(K3 + 'KLAIM_ASURANSI_PCT', '', '*', KLAIM_ASURANSI)

# ---------- E3 dan lapis khususnya
for s in S3:
    add(K3 + 'LINI_TAHAP', ix(s=s), '*', LINI3[s]); add(K3 + 'SHIFT_TAHAP', ix(s=s), '*', SHIFT3[s]); add(K3 + 'JAM_SHIFT_TAHAP', ix(s=s), '*', JAMSHIFT3[s])
    add(K3 + 'HENTI_TAHAP', ix(s=s), '*', HENTI3[s]); add(K3 + 'KAP_JAM_TAHAP', ix(s=s), '*', KAP3[s]); add(K3 + 'ORANG_TAHAP', ix(s=s), '*', ORANG3[s])
    if s in BORONG3: add(E3 + 'TARIF_BORONG', ix(s=s), '*', BORONG3[s])
for (p, s), v in JM3.items(): add(K3 + 'JAM_MESIN_UNIT_L3', ix(p=p, s=s), '*', v)
for (p, s), v in JO3.items(): add(K3 + 'JAM_ORANG_UNIT_L3', ix(p=p, s=s), '*', v)
for s, v in SHIFT_CAD3.items(): add(E3 + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT3.items(): add(E3 + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
add(E3 + 'HC_HARIAN', '', '*', HC_HARIAN3)
# rute produk (BP-SKEMA §14): bibit tidak lewat pengolahan log, chip tidak lewat pembibitan; penanda TIDAK_LEWAT = YA dan
# rendemen tahap itu tidak diisi (dulu diisi 1 di sel engine karena REND_PCT kosong dihitung nol; dicabut Des 2026)
for p, s in TIDAK_LEWAT3: add(E3 + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
add(K3 + 'REND_BIBIT', '', '*', REND_BIBIT); add(K3 + 'REND_CHIP', '', '*', REND_CHIP); add(K3 + 'KOEF_KULIT', '', '*', KOEF_KULIT)
add(K3 + 'HARGA_KULIT', '', '*', HARGA_KULIT); add(E3 + 'BIAYA_IKUTAN_PCT', ix(b=KULIT), '*', BIAYA_IKUTAN); add(E3 + 'DIO_IKUTAN', ix(b=KULIT), '*', DIO_IKUTAN)
add(K3 + 'RESEP_MEDIA', '', '*', RESEP_MEDIA); add(K3 + 'HARGA_MEDIA', '', '*', HARGA_MEDIA)
add(K3 + 'RESEP_LOG', '', '*', RESEP_LOG); add(K3 + 'HARGA_ANGKUT', '', '*', HARGA_ANGKUT)
add(K3 + 'RESEP_PENOLONG', '', '*', RESEP_PENOLONG); add(K3 + 'HARGA_PENOLONG', '', '*', HARGA_PENOLONG)
add(E3 + 'REFAKSI_PCT', ix(m=KBULAT), '*', REFAKSI_KAYU)
for m, v in SELISIH3.items(): add(E3 + 'SELISIH_PAKAI', ix(m=m), '*', v)
for m, v in DIO_BAHAN3.items(): add(K3 + 'DIO_KAYU_PABRIK', ix(m=m), '*', v)
add(K3 + 'LISTRIK_UNIT', '', '*', LISTRIK_UNIT); add(K3 + 'HARGA_ENERGI_CHIP', '', '*', HARGA_ENERGI_CHIP)
for k, v in POOL3_L3.items(): add(K3 + k, '', '*', v)
for g, v in POOL3_DASAR.items(): add(E3 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL3_TARIF.items(): add(E3 + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL3_VAR.items(): add(E3 + 'POOL_VAR_PCT', ix(g=g), '*', v)
for p, v in LUAS3.items(): add(E3 + 'LUAS_PRODUK', ix(p=p), '*', v)
add(K3 + 'KAP_NORMAL_E3', '', '*', KAP_NORMAL3); add(K3 + 'PORSI_BERSAMA_E3', '', '*', PORSI_BERSAMA3)
for p in P3:
    add(K3 + 'DIO_PRODUK_E3', ix(p=p), '*', DIO_PRODUK[p]); add(K3 + 'HARI_WIP_E3', ix(p=p), '*', HARI_WIP[p])
    if p in AFKIR_NURSERY: add(K3 + 'AFKIR_BIBIT_NURSERY', ix(p=p), '*', AFKIR_NURSERY[p])
addt(K3 + 'VOL_CHIP', '', VOL_CHIP); addt(K3 + 'HARGA_CHIP', '', HARGA_CHIP)
add(K3 + 'POTONGAN_MUTU_CHIP', '', '*', POTONGAN_CHIP); add(K3 + 'RETUR_CHIP', '', '*', RETUR_CHIP)
add(K3 + 'TARIF_PUNGUTAN', '', '*', TARIF_PUNGUTAN); add(K3 + 'HARI_BAYAR_PUNGUTAN', '', '*', HARI_BAYAR_PUNGUTAN)
addt(K3 + 'JALAN_CAPEX', '', JALAN_CAPEX); addt(K3 + 'SISA_UMUR_JALAN', '', SISA_UMUR_JALAN)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo_awal dan tb_awal
SA = []
def sa(i, x, v): SA.append([i, x, num(v)])
ckpn = {c: F(PIUTANG0[c]) * F(str(KANAL_L1[c][3])) for c in PIUTANG0}
sa('L1.15.KAS', '', O['kas'])
for c in CL1: sa('L1.14.PIUTANG', ix(c=c), PIUTANG0.get(c, 0)); sa('L1.14.CKPN_SALDO', ix(c=c), ckpn.get(c, 0))
NW0 = {}
for h in H:
    d = POP0[h]; kg = d['POP'] * d['BOBOT']
    NW0[h] = F(PORSI_NW.get(h, 0)) * (kg * HARGA_WAJAR[h] * (1 - F(str(BIAYA_JUAL_NW[h]))) - d['BIO'])     # penyesuaian nilai wajar pembuka
    sa(E4 + 'POP', ix(h=h), d['POP']); sa(E4 + 'MASUK_KUM', ix(h=h), d['MASUK_KUM']); sa(E4 + 'KELUAR_KUM', ix(h=h), d['KELUAR_KUM'])
    sa(E4 + 'UMUR', ix(h=h), d['UMUR']); sa(E4 + 'BOBOT', ix(h=h), d['BOBOT']); sa(E4 + 'KG_HIDUP', ix(h=h), kg)
    sa(E4 + 'HASIL_KG_KUM', ix(h=h), 0); sa(E4 + 'BIO_BIAYA', ix(h=h), d['BIO']); sa(E4 + 'ADJ_NW', ix(h=h), NW0[h])
for m in M4: sa(E4 + 'STOK_UNIT', ix(m=m), STOK4[m][0]); sa(E4 + 'SALDO_BAHAN', ix(m=m), STOK4[m][1])
for p in P4: sa(E4 + 'STOK_KG', ix(p=p), HASIL0[p][0]); sa(E4 + 'SALDO_HASIL', ix(p=p), HASIL0[p][1])
sa(E4 + 'UTANG_PLASMA', '', 0)
for m in M3: sa(E3 + 'STOK_UNIT', ix(m=m), STOK3[m][0]); sa(E3 + 'SALDO_BAHAN', ix(m=m), STOK3[m][1])
for p in P3: sa(E3 + 'SALDO_WIP', ix(p=p), WIP3[p]); sa(E3 + 'STOK_JADI_UNIT', ix(p=p), FG3[p][0]); sa(E3 + 'SALDO_JADI', ix(p=p), FG3[p][1])
for p, v in HPP_UNIT0.items(): sa(E3 + 'HPP_UNIT', ix(p=p), v)
for b in B3: sa(E3 + 'STOK_IKUTAN_UNIT', ix(b=b), IK3[b][0]); sa(E3 + 'SALDO_IKUTAN', ix(b=b), IK3[b][1])
sa(E3 + 'SALDO_ASET_LAIN', '', ASET_JALAN0); sa(E3 + 'SALDO_UTANG_ROYALTI', '', UTANG_ROYALTI0); sa(E3 + 'SALDO_PROVISI_LAIN', '', 0)
isi = {(r[0], r[1]): r[3] for r in IS}
ASET = [a for t, _, a, _ in ang if t == 'a']
harga = {a: F(isi.get(('L1.11.HARGA_AWAL', ix(a=a)), 0)) for a in ASET}
akum = {a: F(isi.get(('L1.11.AKUM_AWAL', ix(a=a)), 0)) for a in ASET}
for a in ASET: sa('L1.11.HARGA', ix(a=a), harga[a]); sa('L1.11.AKUM', ix(a=a), akum[a]); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), O['ki']); sa('L1.12.PINJAMAN', ix(f='rekening koran'), O['rk'])
sa('L1.12.ROU', ix(l='lapangan penimbunan sewaan'), 0); sa('L1.12.LIAB_SEWA', ix(l='lapangan penimbunan sewaan'), 0)
sa('L1.12.PREPAID_SALDO', '', O['prepaid']); sa('L1.12.AKRUAL', '', O['akrual']); sa('L1.12.PROVISI', '', 0)
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan']); sa('L1.14.UTANG_LAIN', '', O['utang_lain'])
for k in KK_:
    sa('L1.9.UTANG_GAJI', ix(k=k), O['gaji'][k]); sa('L1.9.UTANG_BPJS', ix(k=k), O['bpjs'][k])
    sa('L1.9.UTANG_THR', ix(k=k), O['thr'][k]); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', O['imbalan']); sa('L1.13.SALDO_PPN', '', O['ppn']); sa('L1.13.UTANG_PPH', '', 0)
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0); sa('L1.13.MODAL', '', O['modal'])
jml_nilai = lambda d: sum(F(v) for _, v in d.values())
TB0 = [('KAS', O['kas']), ('PIUTANG', sum(PIUTANG0.values())), ('CKPN', -sum(ckpn.values())), ('PREPAID', O['prepaid']),
       ('PERS_BAHAN', jml_nilai(STOK3) + jml_nilai(STOK4)), ('PERS_WIP', sum(WIP3.values())), ('PERS_JADI', jml_nilai(FG3)), ('PERS_IKUTAN', jml_nilai(IK3)),
       ('PERS_PANEN', jml_nilai(HASIL0)), ('ASET_BIO_BIAYA', sum(POP0[h]['BIO'] for h in H)), ('ASET_BIO_NW', sum(NW0.values())),
       ('K3_ASET_ENGINE', ASET_JALAN0), ('ASET_TETAP', sum(harga.values())), ('AKUM', -sum(akum.values())),
       ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('AKRUAL', -O['akrual']), ('K3_UTANG_ROYALTI', -UTANG_ROYALTI0),
       ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())), ('UTANG_BPJS', -sum(O['bpjs'].values())),
       ('LIAB_IMBALAN', -O['imbalan']), ('UTANG_PPN', -O['ppn']), ('UTANG_BANK', -(O['ki'] + O['rk'])), ('MODAL', -O['modal'])]
laba = sum(F(v) for _, v in TB0)                     # saldo laba ditahan = penyeimbang neraca pembuka
assert laba > 0, laba
TB0.append(('SALDO_LABA', -laba))
sa('L1.13.SALDO_LABA', '', laba); sa('L1.13.AKUM_OCI', '', 0)
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ------------------------------------------------------------------ pemeriksaan berkas
assert sum(F(v) for _, v in TB0) == 0
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA', E3 + 'SALDO_IKUTAN': 'PERS_IKUTAN',
         E3 + 'SALDO_BAHAN': 'PERS_BAHAN', E4 + 'SALDO_BAHAN': 'PERS_BAHAN', E3 + 'SALDO_WIP': 'PERS_WIP', E3 + 'SALDO_JADI': 'PERS_JADI',
         E4 + 'SALDO_HASIL': 'PERS_PANEN', E4 + 'BIO_BIAYA': 'ASET_BIO_BIAYA', E4 + 'ADJ_NW': 'ASET_BIO_NW', E3 + 'SALDO_ASET_LAIN': 'K3_ASET_ENGINE',
         E3 + 'SALDO_UTANG_ROYALTI': 'K3_UTANG_ROYALTI'}
kuantitas = {E3 + 'STOK_UNIT', E3 + 'STOK_JADI_UNIT', E3 + 'STOK_IKUTAN_UNIT', E3 + 'HPP_UNIT', E4 + 'STOK_UNIT', E4 + 'STOK_KG'} | \
            {E4 + x for x in ('POP', 'MASUK_KUM', 'KELUAR_KUM', 'UMUR', 'BOBOT', 'KG_HIDUP')}
jml = {}
for i, x, v in SA:
    if i in mapsa: jml[mapsa[i]] = jml.get(mapsa[i], 0) + F(v)
    else: assert F(v) == 0 or i in kuantitas, i
for a, v in TB0: assert abs(jml[a]) == abs(F(v)), (a, jml[a], v)
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
for r in csv.DictReader(open(OUT + '/paket/registry-L2-E3.csv', encoding='utf-8')):   # DAFTAR-INPUT.csv dibuat sebelum penanda rute
    if r['id'] == E3 + 'TIDAK_LEWAT' and r['id'] not in di: di[r['id']] = r
for i, x, per, v in IS:
    assert i in di, i
    dims = [d for d in di[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
    assert di[i]['tipe'] == 'ASUMSI' or i.startswith('L1.11.'), (i, di[i]['tipe'])   # register aset tetap pembuka (K-06)
ps = {r['id']: r for r in rd('POS-SALDO.csv')}
for i, x, v in SA:
    dims = [d for d in ps[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
# anggota per lingkup: tiap indeks isian harus anggota lingkup engine barisnya (L3 mengikuti engine tujuan masuk_ke atau rujukan balik)
lk_ang = {}
for d, lk, a, _ in ang: lk_ang.setdefault(d, {}).setdefault(lk, set()).add(a)
L3_E4 = {'POKOK_HA', 'LUAS_TANAM', 'SULAM_PCT', 'DOSIS_TAHUN', 'HK_HA_TAHUN'}
def lingkup(i):
    if i.startswith('L2.E'): return i.split('.')[1]
    if i.startswith(K3):
        mk = di[i]['masuk_ke']
        if mk: return mk.split('.')[1]
        return 'E4' if i[len(K3):] in L3_E4 else 'E3'
    return 'L1'
for row in IS + [[r[0], r[1]] for r in SA]:
    for kv in filter(None, row[1].split('|')):
        d, v = kv.split('=', 1); lks = lk_ang[d]
        lk = lingkup(row[0]) if lingkup(row[0]) in lks else 'L1'
        assert v in lks[lk], (row[0], kv, lk)
for i, x, per, v in IS:                                   # teks hamparan harus anggota hamparan
    if i == K3 + 'HAMPARAN_BLOK': assert v in S4, v
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
# lapis paling khusus: tidak ada sel engine yang diisi padahal punya pengisi lapis 3
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-59.csv', encoding='utf-8')))
isi_engine = {(i, x) for i, x, _, _ in IS if i.startswith('L2.E')}
for r in reg:
    if r['tipe'] == 'DIMENSI': continue
    for tuj in filter(None, [r['masuk_ke']]):
        mm = re.match(r'(L2\.E\d+\.\w+)(?:\[(.*)\])?', tuj); tid, sel = mm.group(1), mm.group(2) or ''
        tetap = dict(kv.split('=', 1) for kv in sel.split(',') if '=' in kv)
        for i, x in isi_engine:
            if i != tid: continue
            dx = dict(kv.split('=', 1) for kv in x.split('|') if kv)
            assert not all(dx.get(k) == v for k, v in tetap.items()), ('isi di lapis 3', i, x, r['id'])

# ------------------------------------------------------------------ porsi kanal pabrik chip sendiri (E4) = pembelian kayu E3 / JUAL_P E4
# Jalan mesin sementara ke /tmp/p59_porsi; BELI_UNIT kayu E3 dan JUAL_P E4 tidak bergantung pada porsi ini, jadi satu kali cukup.
decimal.getcontext().prec = 34
D = decimal.Decimal
subprocess.run(['python3', '-I', '/home/claude/mesin/hitung.py', OUT + '/paket', MAS, '/tmp/p59_porsi'], check=True, stdout=subprocess.DEVNULL)
hasil = {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in csv.DictReader(open('/tmp/p59_porsi/hasil.csv'))}
for n, t in enumerate(T):
    beli = D(hasil[(E3 + 'BELI_UNIT', ix(m=KBULAT), t)]); jual = D(hasil[(E4 + 'JUAL_P', ix(p=KAYU), t)])
    assert 0 < beli < jual, (t, beli, jual)
    PORSI_TRANSFER[n] = format(beli / jual, 'f')
IS = [r for r in IS if r[0] != K3 + 'PORSI_KANAL_KAYU']
for t, v in zip(T, PORSI_TRANSFER):
    add(K3 + 'PORSI_KANAL_KAYU', ix(p=KAYU, c=PCHIP), t, v); add(K3 + 'PORSI_KANAL_KAYU', ix(p=KAYU, c=PLOG), t, format(1 - D(v), 'f'))
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)
print('porsi kanal pabrik chip sendiri', [v[:8] for v in PORSI_TRANSFER])
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0), '| saldo laba pembuka', num(laba))
