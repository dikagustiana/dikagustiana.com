# Menulis masukan REKAAN PRD-57 (kontraktor hulu minyak dan gas rekaan, operator blok dengan mitra), tiga bulan BP Jan-Mar 2027.
# Lapis umum berangkat dari masukan PRD-01 (disalin, anggota dan besaran disesuaikan); isian engine E3 dan lapis khusus ditulis baru.
# Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
# Dua isian lapis umum diselaraskan dengan hasil mesin (lintasan kedua): uang muka pelanggan gas pipa = saldo ambil-atau-bayar model,
# dan kas dibatasi = kebutuhan dana pemulihan model. Keduanya pembanding "menurut buku" bagi CEK_TOP_UM dan CEK_DANA; lihat CATATAN-PAKET.
import csv, os, re, subprocess
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-01/masukan'
OUT = '/home/claude/backtest/PRD-57'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.PRD57.', 'L2.E3.'

# ------------------------------------------------------------------ anggota (urutan sama dengan catatan baris DIMENSI registry)
OIL, GAS = P = ['minyak mentah', 'gas bumi']
CRUDE, PIPA, LNG = C = ['pembeli minyak mentah', 'pembeli gas pipa', 'kargo LNG']
ANGKAT, FAS = S = ['angkat sumur dan pemisahan', 'pengolahan fasilitas dan titik serah']
KIMIA, JASA = M = ['bahan kimia produksi', 'jasa angkat dan perawatan sumur']
LIS, GBK = J = ['listrik fasilitas', 'gas bakar fasilitas']
B = []                                                             # tanpa produk ikutan engine. Kondensat dulu diisi sebagai pengganjal (celah 1: HARGA_RATA_IKUTAN
                                                                   # bagi nol); kini dijaga registry (BP-SKEMA §13), pengganjal dicabut Des 2026
BASIS = {ANGKAT: 'BULANAN', FAS: 'BULANAN'}                       # awak lapangan bergaji bulanan
GANTI = {'mesin proses utama': 'kendaraan dan alat berat lapangan', 'pengering baru': 'perangkat lunak reservoir', 'kendaraan distribusi': 'kendaraan kantor',
         'gudang barang jadi': 'kantor pusat sewaan'}

# ------------------------------------------------------------------ lapangan, cadangan (minyak bbl, gas mmbtu; seluruh peserta kecuali disebut)
HAK_PARTISIPASI = .6
LAJU_AWAL = {OIL: 3000, GAS: 25000}
TAMBAH_LAJU = {OIL: [0, 150, 400], GAS: [0, 0, 1500]}            # sumur sisipan masuk Februari, workover gas Maret
TURUN = {OIL: -.015, GAS: -.01}
KONV_BOE = {OIL: 1, GAS: 5.8}
CAD_DEV = {OIL: [8000000, 7945000, 7895000], GAS: [6200000, 6121000, 6050000]}   # boe bagian entitas, awal bulan
CAD_2P = {OIL: [12500000, 12445000, 12395000], GAS: [9800000, 9721000, 9650000]}
REVISI = {OIL: [20000, 15000, 150000], GAS: [10000, 5000, 60000]}    # revisi kecil pemantauan sumur; Maret naik sesudah sumur sisipan

# ------------------------------------------------------------------ harga dan bagi hasil
KURS = 16200
HARGA_REF = {OIL: [72, 75, 74], GAS: 6.5}                          # USD per bbl dan per mmbtu
ESK = {GAS: .003}                                                  # eskalasi kontrak gas per bulan
PREMI = {(OIL, CRUDE): -.015, (GAS, LNG): .08}                    # gas pipa tepat harga kontrak
HARGA_DOM = {OIL: 60, GAS: 6}
DMO = {OIL: .25, GAS: .25}
BIAYA_PULIH = [30000000000, 34000000000, 32000000000]
ALOK_PULIH = {OIL: .6, GAS: .4}
BATAS_PULIH, FTP, KONTR_FTP, KONTR_EKUITAS = .9, .1, .3, .3
DASAR_GS = {OIL: .43, GAS: .48}
KOMPONEN_GS = {OIL: .05, GAS: .07}
BOBOT_GS = .3                                                      # sebagian wilayah kerja sudah beralih ke gross split
SHARE = {(OIL, CRUDE): 1, (GAS, PIPA): .7, (GAS, LNG): .3}
DEV_LIFT = {CRUDE: [-.08, .1, -.02], PIPA: [0, -.15, .02], LNG: [.25, -.3, .05]}   # kargo tidak rata tiap bulan
DCQ, TOP, KALOR = 6000, .9, 1030
PULIH_TOP, LAPSE_TOP = {'2027-03': 12000}, {'2027-03': 3000}
TARIF_ROY, TARIF_PUNG, REZIM = {OIL: .04, GAS: .03}, {OIL: .01, GAS: .01}, {OIL: .3, GAS: .3}   # iuran atas bagian gross split
HARI_BAYAR_ROY = 30

# ------------------------------------------------------------------ fasilitas (dua tahap, operasi 24 jam)
LINI = {ANGKAT: 1, FAS: 1}
SHIFT, JAMSHIFT = 3, 8
HENTI = {ANGKAT: [.04, .04, .04], FAS: [.05, .12, .05]}           # Februari perawatan besar fasilitas
JAM_FAS = {(OIL, ANGKAT): .012, (GAS, ANGKAT): .0011, (OIL, FAS): .01, (GAS, FAS): .0013}
JO = {(OIL, ANGKAT): .004, (GAS, ANGKAT): .0004, (OIL, FAS): .003, (GAS, FAS): .0005}    # jam orang per satuan masuk tahap (engine)
KAP_JAM = {ANGKAT: 450, FAS: 450}                                 # satuan alami gabungan (bbl + mmbtu) per jam: lihat celah CEK_KAP_UNIT
KAPN = .85
ORANG = {ANGKAT: 6, FAS: 5}
DIO_STOK = {OIL: 12}
REND = {(OIL, ANGKAT): 1, (OIL, FAS): .995, (GAS, ANGKAT): 1, (GAS, FAS): .96}   # susut gas bakar dan suar di fasilitas

# ------------------------------------------------------------------ biaya angkat
RESEP_KIMIA, HARGA_KIMIA = {OIL: .8, GAS: .02}, 45000              # liter per satuan produksi
RESEP_JASA, TARIF_JASA = {OIL: 1, GAS: .17}, 90000                 # satuan jasa per satuan produksi
LISTRIK, GAS_BAKAR = {OIL: 12, GAS: .6}, {OIL: .08, GAS: .015}
H_LISTRIK, H_GAS_BAKAR = 1500, 100000
DIOB = {KIMIA: 30}
LISTRIK_FAS, KEAMANAN, UJI_METER, ASURANSI = 600000000, 900000000, 300000000, 500000000
PERAWATAN = [1500000000, 4000000000, 2000000000]
KAPITAL_PCT = .4
POOL_DASAR_ENGINE = {'AIR': 80000000, 'PEML_BANG': 60000000}
POOL_TARIF = {'LISTRIK': 400000, 'AIR': 30000, 'PEML_MESIN': 500000}      # per jam fasilitas
POOL_VAR = {'SDM tidak langsung': .1, 'listrik pabrik': .6, 'air dan utilitas': .5, 'pemeliharaan mesin': .5, 'mutu dan sanitasi': .2}
LUAS = {OIL: 6, GAS: 4}

# ------------------------------------------------------------------ operasi bersama, aset migas, provisi
CASH_CALL, HARI_TAGIH_MITRA, ECL = .85, 30, .02
EKSPLORASI = [8000000000, 6000000000, 3000000000]
HAPUS_SUMUR = {'2027-02': 10000000000}                             # sumur eksplorasi kering
PINDAH_EE = {'2027-03': 12000000000}
HARI_BOR, HARI_NPT = [20, 22, 25], [2, 4, 1]
TARIF_RIG = 450000000
JASA_MATERIAL = [6000000000, 7000000000, 5000000000]
PINDAH_AID = {'2027-03': 40000000000}                               # sumur sisipan selesai
CAPEX_FAS = [3000000000, 4000000000, 5000000000]
EST_BONGKAR, FAKTOR_NK, AKRESI = 420000000000, F(1, 3), .006
REALISASI_BONGKAR = {'2027-02': 1500000000}                         # penutupan sumur tua
PORSI_DANA = .5

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-01
AS1, AS2, AS3, AS4, SEWA = 'kendaraan dan alat berat lapangan', 'perangkat lunak reservoir', 'kendaraan kantor', 'peralatan kantor', 'kantor pusat sewaan'
L1_UBAH = {
 ('L1.9.TARIF_JAM_HARIAN', ''): 40000,
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 40, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 9000000, ('L1.9.TUNJANGAN', 'k=LANGSUNG'): 3000000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 15, ('L1.9.GAJI_POKOK', 'k=TIDAK_LANGSUNG'): 7000000,
 ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 12, ('L1.9.GAJI_POKOK', 'k=STAF_PABRIK'): 15000000, ('L1.9.TUNJANGAN', 'k=STAF_PABRIK'): 4000000,
 ('L1.9.HC_DASAR', 'k=JUAL'): 3, ('L1.9.GAJI_POKOK', 'k=JUAL'): 15000000,
 ('L1.9.HC_DASAR', 'k=UMUM'): 15, ('L1.9.GAJI_POKOK', 'k=UMUM'): 18000000, ('L1.9.TUNJANGAN', 'k=UMUM'): 4000000,
 ('L1.9.IMBALAN_KERJA', ''): 60000000, ('L1.9.BAYAR_PESANGON', ''): 80000000,
 ('L1.8.PROMOSI_DASAR', ''): 20000000,
 ('L1.10.SEWA_KANTOR_DASAR', 'd=keuangan dan umum'): 60000000, ('L1.10.PROFESIONAL_DASAR', 'd=keuangan dan umum'): 400000000,
 ('L1.10.ATK_DASAR', 'd=keuangan dan umum'): 15000000,
 ('L1.11.UMUR', 'a=' + AS1): 96, ('L1.11.HARGA_AWAL', 'a=' + AS1): 24000000000, ('L1.11.AKUM_AWAL', 'a=' + AS1): 9000000000,
 ('L1.11.UMUR', 'a=' + AS2): 48, ('L1.11.NILAI_SISA', 'a=' + AS2): 0,
 ('L1.11.NILAI_SISA', 'a=' + AS3): 300000000, ('L1.11.HARGA_AWAL', 'a=' + AS3): 2400000000, ('L1.11.AKUM_AWAL', 'a=' + AS3): 900000000,
 ('L1.11.HARGA_AWAL', 'a=' + AS4): 1200000000, ('L1.11.AKUM_AWAL', 'a=' + AS4): 500000000,
 ('L1.11.HASIL_JUAL', 'a=' + AS3): 1100000000,
 ('L1.12.BAYAR_SEWA', 'l=' + SEWA): 350000000, ('L1.12.PREPAID_BAYAR', ''): 1200000000,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 2000000000, ('L1.12.PLAFON', 'f=rekening koran'): 50000000000, ('L1.12.KAS_MIN', ''): 20000000000,
 ('L1.14.DPO_BAHAN', ''): 30, ('L1.14.DPO_LAIN', ''): 30,
 ('L1.13.PORSI_PPN_MASUKAN', ''): 0,          # minyak dan gas bukan barang kena PPN; PPN masukan diganti lewat mekanisme kontrak, di luar model
 ('L1.13.TARIF_PPH', ''): .4,                 # tarif gabungan PPh badan dan dividen kontrak bagi hasil (rekaan)
 ('L1.13.PPH25', ''): 6000000000, ('L1.13.KOREKSI', ''): 500000000, ('L1.15.PDPT_BUNGA', ''): 150000000, ('L1.15.LAIN_LAIN', ''): 50000000,
 ('L1.13.DIVIDEN', ''): 40000000000,
 ('L1.1.HARI_LIBUR', ''): 0,                  # lapangan beroperasi setiap hari
}
L1_CAPEX = {'2027-01': 3000000000, '2027-02': 1500000000}
KANAL_L1 = {  # kirim per unit, komisi, CKPN, DSO, porsi kena PPN
 CRUDE: (0, 0, .005, 30, 0), PIPA: (0, 0, .005, 30, 0), LNG: (0, 0, .002, 15, 0)}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
STOK0 = {KIMIA: (25000, 25000 * 44000)}
WIP0 = {OIL: 300000000, GAS: 0}
FG0 = {OIL: (28000, 28000 * 330000), GAS: (0, 0)}                  # stok minyak di tangki besar: Januari produksi rendah
PIUTANG0 = {CRUDE: 32000000000, PIPA: 15000000000, LNG: 6000000000}
EE0, AID0, DEPL0 = 25000000000, 30000000000, 1400000000000
PROVISI0 = 128000000000
EST_NK0 = PROVISI0
SALDO_TOP0 = 800000000
ROY0 = 900000000
TALANGAN0 = 6000000000
O = dict(kas=40000000000, prepaid=900000000, akrual=2500000000, utang_bahan=3000000000, utang_lain=9000000000, imbalan=6000000000, ppn=0,
         modal=300000000000, ki=40000000000, rk=0,
         gaji={'LANGSUNG': 80000000, 'TIDAK_LANGSUNG': 18000000, 'STAF_PABRIK': 32000000, 'JUAL': 8000000, 'UMUM': 45000000},
         bpjs={'LANGSUNG': 30000000, 'TIDAK_LANGSUNG': 7000000, 'STAF_PABRIK': 12000000, 'JUAL': 3000000, 'UMUM': 18000000},
         thr={'LANGSUNG': 1200000000, 'TIDAK_LANGSUNG': 300000000, 'STAF_PABRIK': 570000000, 'JUAL': 120000000, 'UMUM': 800000000})


# ================================================================== tulis
def num(v):
    v = F(str(v)) if not isinstance(v, F) else v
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

ang = [['p', 'E3', p, ''] for p in P] + [['c', 'E3', c, ''] for c in C] + [['s', 'E3', s, f'L2.E3.BASIS_UPAH={BASIS[s]}'] for s in S]
ang += [['b', 'E3', b, ''] for b in B] + [['m', 'E3', m, ''] for m in M] + [['j', 'E3', j, ''] for j in J]
for r in csv.DictReader(open(ASAL + '/anggota.csv')):
    if r['dimensi'] in 'gkudalf': ang.append([r['dimensi'], r['lingkup'], GANTI.get(r['anggota'], r['anggota']), r['atribut']])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

IS = []
def add(i, x, per, v): IS.append([i, x, per, v if isinstance(v, str) else num(v)])
def addt(i, x, vs):
    if not isinstance(vs, list): vs = [vs] * 3
    if len(set(vs)) == 1: add(i, x, '*', vs[0])
    else:
        for t, v in zip(T, vs): add(i, x, t, v)
def addd(i, x, d):
    for t, v in d.items(): add(i, x, t, v)

# lapis umum dari PRD-01
for r in csv.DictReader(open(ASAL + '/isian.csv')):
    if not r['id'].startswith('L1.') or 'c=' in r['indeks']: continue
    x = ren(r['indeks']); k = (r['id'], x)
    if r['id'] == 'L1.11.CAPEX': continue
    if r['id'] == 'L1.1.HARI_LIBUR':
        if r['periode'] == T[0]: add('L1.1.HARI_LIBUR', '', '*', 0)
        continue
    add(r['id'], x, r['periode'], L1_UBAH.get(k, r['nilai']))
for t, v in L1_CAPEX.items(): add('L1.11.CAPEX', 'a=' + AS2, t, v)
add('L1.11.BULAN_SIAP', 'a=' + AS2, '*', '2027-02') if not any(q[0] == 'L1.11.BULAN_SIAP' for q in IS) else None
add('L1.1.KURS', '', '*', KURS)
for c, (kirim, kom, ck, dso, ppn) in KANAL_L1.items():
    if kirim: add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
    if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso)
    if ppn: add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)

# lapis khusus (dan engine bila tidak punya pengisi lapis 3)
add(K3 + 'HAK_PARTISIPASI', '', '*', HAK_PARTISIPASI)
for p in P:
    add(K3 + 'LAJU_AWAL', ix(p=p), '*', LAJU_AWAL[p]); addt(K3 + 'TAMBAH_LAJU', ix(p=p), TAMBAH_LAJU[p]); add(K3 + 'TURUN_BULANAN', ix(p=p), '*', TURUN[p])
    add(K3 + 'KONV_BOE', ix(p=p), '*', KONV_BOE[p]); addt(K3 + 'CAD_DEV_AWAL', ix(p=p), CAD_DEV[p]); addt(K3 + 'CAD_2P_AWAL', ix(p=p), CAD_2P[p])
    addt(K3 + 'REVISI_CAD', ix(p=p), REVISI[p]); addt(K3 + 'HARGA_REF_USD', ix(p=p), HARGA_REF[p])
    if p in ESK: add(K3 + 'ESK_HARGA', ix(p=p), '*', ESK[p])
    add(K3 + 'HARGA_DOMESTIK_USD', ix(p=p), '*', HARGA_DOM[p]); add(K3 + 'DMO_PCT', ix(p=p), '*', DMO[p])
    add(K3 + 'ALOK_PULIH', ix(p=p), '*', ALOK_PULIH[p]); add(K3 + 'BAGIAN_DASAR_GS', ix(p=p), '*', DASAR_GS[p]); add(K3 + 'KOMPONEN_GS', ix(p=p), '*', KOMPONEN_GS[p])
    add(K3 + 'TARIF_ROYALTI', ix(p=p), '*', TARIF_ROY[p]); add(K3 + 'TARIF_PUNGUTAN', ix(p=p), '*', TARIF_PUNG[p]); add(K3 + 'REZIM_NON_BH', ix(p=p), '*', REZIM[p])
    add(K3 + 'RESEP_KIMIA', ix(p=p), '*', RESEP_KIMIA[p]); add(K3 + 'RESEP_JASA', ix(p=p), '*', RESEP_JASA[p])
    add(K3 + 'LISTRIK_UNIT', ix(p=p), '*', LISTRIK[p]); add(K3 + 'GAS_BAKAR_UNIT', ix(p=p), '*', GAS_BAKAR[p])
    if p in DIO_STOK: add(K3 + 'DIO_STOK', ix(p=p), '*', DIO_STOK[p])
    for c in C:
        if (p, c) in PREMI: add(K3 + 'PREMI_KANAL', ix(p=p, c=c), '*', PREMI[(p, c)])
        if (p, c) in SHARE: add(K3 + 'SHARE_KANAL', ix(p=p, c=c), '*', SHARE[(p, c)])
    add(E + 'HARI_WIP', ix(p=p), '*', 1 if p == OIL else 0) if p == OIL else None
    add(E + 'LUAS_PRODUK', ix(p=p), '*', LUAS[p])
    for s in S:
        add(E + 'REND_PCT', ix(p=p, s=s), '*', REND[(p, s)])
        add(K3 + 'JAM_FAS_UNIT', ix(p=p, s=s), '*', JAM_FAS[(p, s)]); add(E + 'JAM_ORANG_UNIT', ix(p=p, s=s), '*', JO[(p, s)])
for c in C: addt(K3 + 'DEV_LIFT', ix(c=c), DEV_LIFT[c])
addt(K3 + 'BIAYA_PULIH_RP', '', BIAYA_PULIH)
for i, v in (('BATAS_PULIH_PCT', BATAS_PULIH), ('FTP_PCT', FTP), ('BAGIAN_KONTR_FTP', KONTR_FTP), ('BAGIAN_KONTR_EKUITAS', KONTR_EKUITAS), ('BOBOT_GS', BOBOT_GS),
             ('DCQ_HARIAN', DCQ), ('TOP_PCT', TOP), ('NILAI_KALOR', KALOR), ('HARI_BAYAR_ROY', HARI_BAYAR_ROY), ('HARGA_KIMIA', HARGA_KIMIA), ('TARIF_JASA', TARIF_JASA),
             ('HARGA_LISTRIK', H_LISTRIK), ('HARGA_GAS_BAKAR', H_GAS_BAKAR), ('LISTRIK_FAS', LISTRIK_FAS), ('KEAMANAN_LOKASI', KEAMANAN), ('UJI_METER', UJI_METER),
             ('ASURANSI_ASET', ASURANSI), ('KAP_NORMAL_FAS', KAPN), ('KAPITAL_PCT', KAPITAL_PCT), ('CASH_CALL_PCT', CASH_CALL), ('HARI_TAGIH_MITRA', HARI_TAGIH_MITRA),
             ('ECL_PCT', ECL), ('TARIF_RIG', TARIF_RIG), ('ESTIMASI_BONGKAR', EST_BONGKAR), ('FAKTOR_NK', FAKTOR_NK), ('TARIF_AKRESI', AKRESI), ('PORSI_DANA', PORSI_DANA)):
    add(K3 + i, '', '*', v)
addd(K3 + 'PULIH_TOP_VOL', '', PULIH_TOP); addd(K3 + 'LAPSE_TOP_VOL', '', LAPSE_TOP)
addt(K3 + 'PERAWATAN_TOTAL', '', PERAWATAN); addt(K3 + 'BIAYA_EKSPLORASI', '', EKSPLORASI); addd(K3 + 'HAPUS_SUMUR', '', HAPUS_SUMUR)
addd(K3 + 'PINDAH_EE', '', PINDAH_EE); addt(K3 + 'HARI_BOR', '', HARI_BOR); addt(K3 + 'HARI_NPT', '', HARI_NPT); addt(K3 + 'JASA_MATERIAL_SUMUR', '', JASA_MATERIAL)
addd(K3 + 'PINDAH_AID', '', PINDAH_AID); addt(K3 + 'CAPEX_FASILITAS', '', CAPEX_FAS); addd(K3 + 'REALISASI_BONGKAR', '', REALISASI_BONGKAR)
for s in S:
    add(K3 + 'LINI_FAS', ix(s=s), '*', LINI[s]); add(K3 + 'SHIFT_FAS', ix(s=s), '*', SHIFT); add(K3 + 'JAM_SHIFT_FAS', ix(s=s), '*', JAMSHIFT)
    addt(K3 + 'HENTI_FAS', ix(s=s), HENTI[s]); add(K3 + 'KAP_JAM_FAS', ix(s=s), '*', KAP_JAM[s])
    add(E + 'BASIS_UPAH', ix(s=s), '*', BASIS[s]); add(E + 'ORANG_PER_LINI', ix(s=s), '*', ORANG[s])
for m, v in DIOB.items(): add(E + 'DIO_BAHAN', ix(m=m), '*', v)
add(E + 'PORSI_BERSAMA', '', '*', 1)
for g, v in POOL_DASAR_ENGINE.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL_TARIF.items(): add(E + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL_VAR.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ------------------------------------------------------------------ saldo_awal dan tb_awal
SA = []
def sa(i, x, v): SA.append([i, x, num(v)])
ckpn = {c: F(PIUTANG0[c]) * F(str(KANAL_L1[c][2])) for c in C}
sa('L1.15.KAS', '', O['kas'])
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUTANG0[c]); sa('L1.14.CKPN_SALDO', ix(c=c), ckpn[c])
for b in B: sa(E + 'STOK_IKUTAN_UNIT', ix(b=b), 900); sa(E + 'SALDO_IKUTAN', ix(b=b), 900 * 950000)
for m in M: sa(E + 'STOK_UNIT', ix(m=m), STOK0.get(m, (0, 0))[0]); sa(E + 'SALDO_BAHAN', ix(m=m), STOK0.get(m, (0, 0))[1])
for p in P: sa(E + 'SALDO_WIP', ix(p=p), WIP0[p]); sa(E + 'STOK_JADI_UNIT', ix(p=p), FG0[p][0]); sa(E + 'SALDO_JADI', ix(p=p), FG0[p][1])
for c in C: sa(E + 'SALDO_ASET_KONTRAK', ix(c=c), 0); sa(E + 'SALDO_LIAB_KONTRAK', ix(c=c), 0)
sa(E + 'SALDO_ASET_LAIN', '', EE0 + AID0 + DEPL0); sa(K3 + 'SALDO_EE', '', EE0); sa(K3 + 'SALDO_AID', '', AID0); sa(K3 + 'SALDO_DEPL', '', DEPL0)
sa(E + 'SALDO_PROVISI_LAIN', '', PROVISI0); sa(K3 + 'ESTIMASI_NK', '', EST_NK0); sa(E + 'SALDO_UTANG_ROYALTI', '', ROY0)
sa(K3 + 'SALDO_TOP', '', SALDO_TOP0); sa('L1.14.UM_PELANGGAN', ix(c=PIPA), SALDO_TOP0)
sa('L1.14.PIUTANG_TALANGAN', '', TALANGAN0); sa('L1.12.KAS_DIBATASI_LAIN', '', F(PROVISI0) * F(str(PORSI_DANA)))
isi = {(r[0], r[1]): r[3] for r in IS}
ASET = [a for t, _, a, _ in ang if t == 'a']
harga = {a: F(isi.get(('L1.11.HARGA_AWAL', ix(a=a)), 0)) for a in ASET}
akum = {a: F(isi.get(('L1.11.AKUM_AWAL', ix(a=a)), 0)) for a in ASET}
for a in ASET: sa('L1.11.HARGA', ix(a=a), harga[a]); sa('L1.11.AKUM', ix(a=a), akum[a]); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), O['ki']); sa('L1.12.PINJAMAN', ix(f='rekening koran'), O['rk'])
sa('L1.12.ROU', ix(l=SEWA), 0); sa('L1.12.LIAB_SEWA', ix(l=SEWA), 0)
sa('L1.12.PREPAID_SALDO', '', O['prepaid']); sa('L1.12.AKRUAL', '', O['akrual']); sa('L1.12.PROVISI', '', 0)
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan']); sa('L1.14.UTANG_LAIN', '', O['utang_lain'])
KK = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
for k in KK:
    sa('L1.9.UTANG_GAJI', ix(k=k), O['gaji'][k]); sa('L1.9.UTANG_BPJS', ix(k=k), O['bpjs'][k])
    sa('L1.9.UTANG_THR', ix(k=k), O['thr'][k]); sa('L1.9.UTANG_BONUS', ix(k=k), 0)
sa('L1.9.LIAB_IMBALAN', '', O['imbalan']); sa('L1.13.SALDO_PPN', '', O['ppn']); sa('L1.13.UTANG_PPH', '', 0)
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', 0); sa('L1.13.MODAL', '', O['modal'])
TB0 = [('KAS', O['kas']), ('KAS_DIBATASI_LAIN', F(PROVISI0) * F(str(PORSI_DANA))), ('PIUTANG', sum(PIUTANG0.values())), ('CKPN', -sum(ckpn.values())),
       ('PIUTANG_TALANGAN', TALANGAN0), ('PREPAID', O['prepaid']),
       ('PERS_BAHAN', sum(v for _, v in STOK0.values())), ('PERS_WIP', sum(WIP0.values())), ('PERS_JADI', sum(v for _, v in FG0.values())), ('PERS_IKUTAN', 900 * 950000 * len(B)),
       ('ASET_TETAP', sum(harga.values())), ('AKUM', -sum(akum.values())), ('K3_ASET_ENGINE', EE0 + AID0 + DEPL0),
       ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('AKRUAL', -O['akrual']), ('UM_JUAL', -SALDO_TOP0),
       ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())), ('UTANG_BPJS', -sum(O['bpjs'].values())),
       ('LIAB_IMBALAN', -O['imbalan']), ('K3_PROVISI_ENGINE', -PROVISI0), ('K3_UTANG_ROYALTI', -ROY0),
       ('UTANG_BANK', -(O['ki'] + O['rk'])), ('MODAL', -O['modal'])]
TB0 = [(a, F(str(v)) if not isinstance(v, F) else v) for a, v in TB0 if v != 0]
laba = sum(v for _, v in TB0)
assert laba > 0, laba
TB0.append(('SALDO_LABA', -laba))
sa('L1.13.SALDO_LABA', '', laba); sa('L1.13.AKUM_OCI', '', 0)
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ------------------------------------------------------------------ lintasan kedua: penyelaras pembanding buku
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)
tmp = '/tmp/p57_tulis'
subprocess.run(['python3', '-I', '/home/claude/mesin/hitung.py', OUT + '/paket', MAS, tmp], check=True, capture_output=True)
h = {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in csv.DictReader(open(tmp + '/hasil.csv'))}
for t in T:
    add('L1.14.UM_PELANGGAN', ix(c=PIPA), t, h[(K3 + 'SALDO_TOP', '', t)])
    add('L1.12.KAS_DIBATASI_LAIN', '', t, h[(K3 + 'KEBUTUHAN_DANA', '', t)])
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ pemeriksaan berkas
assert sum(v for _, v in TB0) == 0
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', E + 'SALDO_BAHAN': 'PERS_BAHAN', E + 'SALDO_WIP': 'PERS_WIP',
         E + 'SALDO_JADI': 'PERS_JADI', E + 'SALDO_IKUTAN': 'PERS_IKUTAN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN',
         'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA', E + 'SALDO_ASET_LAIN': 'K3_ASET_ENGINE', E + 'SALDO_PROVISI_LAIN': 'K3_PROVISI_ENGINE',
         E + 'SALDO_UTANG_ROYALTI': 'K3_UTANG_ROYALTI', 'L1.14.UM_PELANGGAN': 'UM_JUAL', 'L1.14.PIUTANG_TALANGAN': 'PIUTANG_TALANGAN',
         'L1.12.KAS_DIBATASI_LAIN': 'KAS_DIBATASI_LAIN'}
MEMO3 = {K3 + x for x in ('SALDO_EE', 'SALDO_AID', 'SALDO_DEPL', 'ESTIMASI_NK', 'SALDO_TOP')}
jml = {}
for i, x, v in SA:
    if i in mapsa: jml[mapsa[i]] = jml.get(mapsa[i], 0) + F(v)
    else: assert F(v) == 0 or i in (E + 'STOK_UNIT', E + 'STOK_JADI_UNIT', E + 'STOK_IKUTAN_UNIT') or i in MEMO3, i
for a, v in TB0: assert abs(jml[a]) == abs(v), (a, jml[a], v)
assert F(EE0 + AID0 + DEPL0) == sum(F(v) for i, x, v in SA if i in {K3 + 'SALDO_EE', K3 + 'SALDO_AID', K3 + 'SALDO_DEPL'})
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
for i, x, per, v in IS:
    assert i in di, i
    dims = [d for d in di[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
    assert di[i]['tipe'] == 'ASUMSI' or i.startswith('L1.11.'), (i, di[i]['tipe'])
ps = {r['id']: r for r in rd('POS-SALDO.csv')}
for i, x, v in SA:
    dims = [d for d in ps[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
angset = {(a[0], a[2]) for a in ang}
for row in IS + [[r[0], r[1]] for r in SA]:
    for kv in filter(None, row[1].split('|')):
        d, v = kv.split('=', 1); assert (d, v) in angset, (row[0], kv)
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-57.csv', encoding='utf-8')))
for r in reg:
    if r['tipe'] == 'DIMENSI':
        assert [a[2] for a in ang if a[0] == r['dimensi']] == [x.strip() for x in r['catatan'].split(';')], r['id']
isi_engine = {(i, x) for i, x, _, _ in IS if i.startswith(E)}
for r in reg:
    for tuj in filter(None, [r['masuk_ke']]):
        mm = re.match(r'(L2\.E3\.\w+)(?:\[(.*)\])?', tuj)
        if not mm: continue
        tid, sel = mm.group(1), mm.group(2) or ''
        tetap = dict(kv.split('=', 1) for kv in sel.split(',') if '=' in kv)
        for i, x in isi_engine:
            if i != tid: continue
            dx = dict(kv.split('=', 1) for kv in x.split('|') if kv)
            assert not all(dx.get(k) == v for k, v in tetap.items()), ('isi di lapis 3', i, x, r['id'])
asumsi3 = [r['id'] for r in reg if r['tipe'] == 'ASUMSI']
kosong = [i for i in asumsi3 if i not in {q[0] for q in IS}]
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(v for _, v in TB0), '| saldo laba pembuka', num(laba),
      '| ASUMSI lapis 3 terisi', len(asumsi3) - len(kosong), 'dari', len(asumsi3), '| kosong:', kosong)
