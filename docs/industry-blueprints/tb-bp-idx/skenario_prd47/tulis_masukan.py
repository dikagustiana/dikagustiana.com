# Menulis masukan REKAAN PRD-47 (plant beton siap pakai dan precast dengan kontrak pasang precast, DUA ENGINE), tiga bulan BP Jan-Mar 2027.
#   engine E2 (produksi diskret): plant - beton siap pakai mutu rendah dan mutu tinggi (m3), precast struktur dan precast pelat dan dinding (unit).
#     Kanal plant: penjualan ready mix, penjualan precast putus, pasokan ke kontrak precast sendiri.
#   engine E7 (proyek dan kontrak): kontrak pasang precast - kontrak precast gedung (pemilik swasta, hampir selesai, serah terima Maret)
#     dan kontrak precast infrastruktur (pemilik pemerintah, ditandatangani Februari).
# Aliran antar-engine:
#   (1) elemen precast dipasok plant ke kontrak sendiri: volume pasok = pemakaian elemen di kontrak (L3 PASOK_*), harga jual internal = harga
#       transfer = HPP per unit plant (L3 HARGA_PASOK_*), seluruh kanal pasokan dieliminasi (L3 PORSI_INTERNAL_PASOK = 1); harga rencana elemen
#       di RAP kontrak = harga transfer (L3 TRANSFER_*).
#       Harga beli elemen di engine kontrak (L2.E7.HARGA_LOKAL[m=elemen]) TIDAK punya baris pengisi di registry. Diisi tangan sebesar HPP per unit
#       plant hasil mesin (HARGA_ELEMEN di bawah, dibaca dari keluaran mesin putaran sebelumnya), supaya pembelian elemen di kontrak = penjualan
#       internal plant (L3 CEK_ELIMINASI_INTERNAL = 0). Ini celah registry yang dicatat di CATATAN-PAKET.md, bukan angka penutup diam-diam.
#   (2) biaya bersama lapis umum (SDM langsung, SDM pabrik, penyusutan pabrik) dibagi 70% plant dan 30% kontrak (L3 PORSI_BERSAMA_E2/_E7).
#   (3) kanal lapis umum: piutang, CKPN, PPN per kanal membaca L2.IF gabungan; kanal kedua engine berbeda (3 kanal plant, 2 kelas pemilik).
# Lapis umum berangkat dari masukan OPS-46 (disalin, anggota dinamai ulang, besaran disesuaikan). Paket ini TIDAK punya kunci hitung tangan.
# Pakai: python3 -I tulis_masukan.py   (dua kali bila HPP per unit plant berubah: putaran kedua membaca keluaran mesin putaran pertama)
import csv, os, re, sys
from decimal import Decimal as D
from fractions import Fraction as F

ASAL = '/home/claude/backtest/OPS-46/masukan'
OUT = '/home/claude/backtest/PRD-47'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K, E2, E7 = 'L3.PRD47.', 'L2.E2.', 'L2.E7.'

# ------------------------------------------------------------------ anggota
RMR, RMT, PS, PP = P2 = ['beton siap pakai mutu rendah', 'beton siap pakai mutu tinggi', 'precast struktur', 'precast pelat dan dinding']
CR, CP, CK = C2 = ['penjualan ready mix', 'penjualan precast putus', 'pasokan ke kontrak precast']
BAT, CET, CUR = S2 = ['batching', 'pencetakan precast', 'curing dan finishing']        # urutan hulu ke hilir
SEM, AGR, ADM, BES = M2 = ['semen', 'agregat', 'admixture dan air', 'besi tulangan']
LIS, SOL = J2 = ['listrik plant', 'solar plant']
G2 = ['SDM tidak langsung plant', 'staf plant', 'penyusutan plant', 'listrik plant umum', 'air dan utilitas plant', 'pemeliharaan mesin plant',
      'pemeliharaan bangunan plant', 'rumah tangga plant', 'mutu dan laboratorium', 'asuransi plant']           # urutan SUSUN_g E2
KG, KI = R7 = ['kontrak precast gedung', 'kontrak precast infrastruktur']
ES, EP, SG = I7 = ['ereksi struktur', 'ereksi pelat dan dinding', 'sambungan dan grouting']
SW_, PM = C7 = ['pemilik swasta', 'pemilik pemerintah']
ELS, ELP, GR = M7 = ['elemen struktur', 'elemen pelat dan dinding', 'grout dan bahan sambung']
CRN, TRL, REG = S7 = ['crane ereksi', 'trailer angkut', 'regu ereksi']
G7 = ['sdm tidak langsung lapangan', 'staf proyek', 'penyusutan alat', 'kantor lapangan', 'utilitas lapangan', 'pemeliharaan alat', 'keselamatan kerja',
      'asuransi konstruksi', 'pengamanan lokasi', 'uji mutu lapangan']                                          # urutan SUSUN_g E7
# Des 2026 (pengganjal dicabut, BP-SKEMA §14): ready mix ditandai tidak lewat pencetakan dan curing (TIDAK_LEWAT2 di bawah), jadi borongan
# dikembalikan ke curing dan finishing (dulu BULANAN, borongan dipaksa hanya di batching supaya ready mix tidak kena borongan semu).
BASIS2 = {BAT: 'BORONG', CET: 'JAM', CUR: 'BORONG'}
BASIS7 = {ES: 'JAM', EP: 'BORONG', SG: 'JAM'}
GANTI = {'alat berat lama': 'batching plant dan cetakan', 'perancah baja': 'truk mixer dan pompa', 'alat angkat baru': 'crane ereksi baru',
         'gudang dan base camp': 'lahan yard sewaan', 'pemilik swasta': SW_, 'pemilik pemerintah': PM}

# ================================================================== ENGINE E2: plant (ready mix m3, precast unit)
# Februari musim hujan dan bulan pendek: permintaan ready mix dan precast putus turun; Maret naik.
M3_DIMINTA = {RMR: [3200, 2750, 3450], RMT: [2400, 2050, 2650]}
TOLAK = {RMR: .01, RMT: .015}
HARGA_MUTU = {(RMR, CR): 1150000, (RMT, CR): 1450000, (PS, CP): 6800000, (PP, CP): 2950000}
DISKON_MUTU = {(RMR, CR): .03, (RMT, CR): .02, (PP, CP): .02}
KLAIM_MUTU = {(RMT, CR): .005, (PS, CP): .004}
UNIT_PUTUS = {PS: [140, 120, 175], PP: [320, 280, 410]}
KEMBALI = {RMR: .012, RMT: .015, PS: .005, PP: .005}
REJECT_CETAK = {PS: .02, PP: .025}
REJECT_UJI = {PS: .01, PP: .012}
DIO_YARD = {PS: 20, PP: 15}
HAPUS_YARD = {PS: .003, PP: .004}
MIX = {RMR: {SEM: .3, AGR: 1.9, ADM: 2}, RMT: {SEM: .42, AGR: 1.8, ADM: 4},
       PS: {SEM: .65, AGR: 2.8, ADM: 6, BES: 180}, PP: {SEM: .32, AGR: 1.45, ADM: 3, BES: 60}}      # ton, ton, liter, kg per unit
VARIAN = {SEM: .01, AGR: .02, ADM: .01, BES: .015}
HARGA_BELI = {SEM: [1300000, 1300000, 1340000], AGR: 245000, ADM: 26000, BES: [13500, 13800, 13800]}
HARI_STOK = {SEM: 7, AGR: 10, ADM: 20, BES: 25}
ENERGI = {(RMR, BAT, LIS): 3, (RMT, BAT, LIS): 3.2, (PS, BAT, LIS): 4.5, (PP, BAT, LIS): 2.4,
          (RMR, BAT, SOL): .6, (RMT, BAT, SOL): .6, (PS, BAT, SOL): 1, (PP, BAT, SOL): .5,
          (PS, CET, LIS): 12, (PP, CET, LIS): 6, (PS, CUR, LIS): 8, (PP, CUR, LIS): 4, (PS, CUR, SOL): 3, (PP, CUR, SOL): 1.5}
HARGA_ENERGI = {LIS: 1450, SOL: 13500}
KIRIM = {CR: 95000, CP: 180000}           # kanal pasokan ke kontrak sendiri tidak diisi: angkut ke lokasi kontrak dipikul kontrak (subkon angkut)
LINI = {BAT: 1, CET: 2, CUR: 1}
KAP = {BAT: 60, CET: 1.5, CUR: 2.5}
SHIFT = {BAT: 2, CET: 2, CUR: 3}
JAM_SHIFT = {BAT: 8, CET: 8, CUR: 8}
HENTI = {BAT: .1, CET: .12, CUR: .05}
JM = {(RMR, BAT): .02, (RMT, BAT): .02, (PS, BAT): .03, (PP, BAT): .016, (PS, CET): .9, (PP, CET): .45, (PS, CUR): .5, (PP, CUR): .3}
ORANG = {BAT: 3, CET: 6, CUR: 3}
JO = {(RMR, BAT): .03, (RMT, BAT): .03, (PS, BAT): .05, (PP, BAT): .03, (PS, CET): 2.5, (PP, CET): 1.2, (PS, CUR): 1, (PP, CUR): .5}
SHIFT_CAD = {CET: 1}; BIAYA_SHIFT = {CET: 45000000}
BORONG2 = {BAT: 8000, CUR: 25000}      # curing: Rp per unit precast keluar (REKAAN; tarif yang disebut di CATATAN-PAKET celah 4)
# rute: ready mix (m3) hanya lewat batching; precast lewat ketiga stasiun. Dulu tanpa penanda: ready mix tercatat masuk pencetakan dan curing
# tanpa jam mesin/orang (arus semu, CEK_KAP_UNIT pencetakan negatif).
TIDAK_LEWAT2 = {(p, s) for p in (RMR, RMT) for s in (CET, CUR)}
HC_HARIAN2 = 10
KAP_NORMAL2 = .75
HARI_WIP = {PS: 2, PP: 2}
LUAS2 = {RMR: 800, RMT: 800, PS: 3000, PP: 2500}
POOL2_DASAR = {'LISTRIK': 45000000, 'AIR': 12000000, 'PEML_MESIN': 30000000, 'PEML_BANG': 8000000, 'RT_PABRIK': 6000000, 'MUTU': 15000000, 'ASURANSI_PABRIK': 9000000}
POOL2_TARIF = {'LISTRIK': 25000, 'AIR': 6000, 'PEML_MESIN': 20000}
POOL2_VAR = {G2[0]: .2, G2[3]: .6, G2[4]: .5, G2[5]: .4, G2[8]: .3}
PORSI_BERSAMA2 = .7
PORSI_INTERNAL_PASOK = 1

# ================================================================== ENGINE E7: kontrak pasang precast
VOL_PASANG = {(KG, ES): 1200, (KG, EP): 2400, (KG, SG): 3600, (KI, ES): 900, (KI, EP): 1600, (KI, SG): 2500}
KOEF = {(ES, ELS): 1, (EP, ELP): 1, (SG, GR): 35}             # elemen per unit item; kg grout per titik sambung
HARGA_GROUT = 7500
RAP_PASANG = {(KG, ES): 450000, (KG, EP): 220000, (KG, SG): 90000, (KI, ES): 520000, (KI, EP): 240000, (KI, SG): 100000}
RAP_ALAT = {(KG, ES): 600000, (KG, EP): 250000, (KG, SG): 20000, (KI, ES): 750000, (KI, EP): 280000, (KI, SG): 25000}
RAP_OVH = {KG: 1400000000, KI: 1300000000}
MARKUP = {KG: .12, KI: .14}
NILAI_LANGSUNG = {KG: 19500000000}                     # kontrak gedung ditandatangani 2026 dengan nilai tetap; infrastruktur dari RAP dan markup
DISKON_NEGO = {KI: .02}
BULAN_TTD = {KG: '2026-06', KI: '2027-02'}
BULAN_SERAH = {KG: '2027-03', KI: '2027-12'}
KURVA = {(KG, ES): [.08, .08, .09], (KG, EP): [.1, .1, .1], (KG, SG): [.11, .12, .12],
         (KI, ES): [0, .05, .08], (KI, EP): [0, .03, .06], (KI, SG): [0, .02, .05]}
KURVA0 = {(KG, ES): .75, (KG, EP): .7, (KG, SG): .65}
TERMIN = {KG: [.1, .1, .08], KI: [0, 0, .05]}
UM_PCT = {KG: .1, KI: .15}
RETENSI = {KG: .05, KI: .05}
SUBKON = {(KG, EP): (.3, 480000), (KI, ES): (.2, 1250000), (KI, EP): (.4, 520000)}
GARANSI7 = {KG: .01, KI: .01}
BIAYA_PERBAIKAN = {(KG, '2027-03'): 20000000}
OVERRUN = {KG: .02}
MOBIL_DEMOB = {(KI, '2027-02'): 180000000, (KG, '2027-03'): 60000000}
VOL_VO = {(KG, EP, '2027-02'): 40}; VO_SAH = {KG: .8}
TENDER = {SW_: dict(DITAWAR=[8e9, 0, 12e9], DILEWATI=[3e9, 2e9, 0], WIN=.25, TELAAH=.0005, AWAL=.005),
          PM: dict(DITAWAR=[0, 20e9, 0], DILEWATI=[5e9, 0, 6e9], WIN=.3, TELAAH=.0004, AWAL=.006)}
UNIT_SD = {CRN: 2, TRL: 3, REG: 3}; SHIFT7 = {CRN: 1, TRL: 1, REG: 1}; JAM_SHIFT7 = {CRN: 8, TRL: 8, REG: 8}; HENTI7 = {CRN: .1, TRL: .05}
JAM_SD = {(ES, CRN): .8, (ES, TRL): .6, (ES, REG): .8, (EP, CRN): .35, (EP, TRL): .3, (EP, REG): .4, (SG, REG): .25}
SEWA = {CRN: (.2, 650000)}
JAM_HARI_ORANG = 8; JO7 = {ES: 6, EP: 3, SG: 1.5}; HC_HARIAN7 = 8; BORONG7 = {EP: 60000}
POOL7_DASAR = {'KANTOR_LAP': 25000000, 'UTIL_LAP': 12000000, 'PEML_ALAT': 15000000, 'KESELAMATAN': 10000000, 'ASURANSI_CAR': 8000000, 'PENGAMANAN': 6000000,
               'UJI_MUTU': 5000000}
POOL7_TARIF = {'UTIL_LAP': [20000, 20000, 21000], 'PEML_ALAT': 15000, 'UJI_MUTU': .001}
POOL7_VAR = {G7[0]: .3, G7[4]: .5, G7[5]: .4, G7[9]: .6}
KAP_NORMAL7 = .6
LUAS7 = {KG: [3000, 3000, 2000], KI: [0, 5000, 5000]}
HARGA_LOKAL7 = {GR: 7800}; DIO7 = {GR: 15}; USANG7 = {GR: .02}; SELISIH7 = {GR: .03}
PORSI_BERSAMA7 = .3

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap OPS-46
L1_UBAH = {
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 45, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 4200000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 15, ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 12, ('L1.9.HC_DASAR', 'k=JUAL'): 8, ('L1.9.HC_DASAR', 'k=UMUM'): 9,
 ('L1.8.PROMOSI_DASAR', ''): 20000000,
 ('L1.11.UMUR', 'a=batching plant dan cetakan'): 120, ('L1.11.HARGA_AWAL', 'a=batching plant dan cetakan'): 8400000000,
 ('L1.11.AKUM_AWAL', 'a=batching plant dan cetakan'): 3100000000, ('L1.11.TGL', 'a=batching plant dan cetakan'): '2023-01',
 ('L1.11.NILAI_SISA', 'a=batching plant dan cetakan'): 1200000000,
 ('L1.11.UMUR', 'a=truk mixer dan pompa'): 96, ('L1.11.HARGA_AWAL', 'a=truk mixer dan pompa'): 3600000000,
 ('L1.11.AKUM_AWAL', 'a=truk mixer dan pompa'): 1600000000, ('L1.11.TGL', 'a=truk mixer dan pompa'): '2023-01',
 ('L1.12.KAS_MIN', ''): 3000000000, ('L1.12.PLAFON', 'f=rekening koran'): 8000000000,
 ('L1.12.ANGSURAN', 'f=kredit investasi'): 200000000, ('L1.13.PPH25', ''): 120000000, ('L1.13.DIVIDEN', ''): 800000000,
 ('L1.18.BIAYA_BERSAMA', ''): 60000000,
}
KANAL_L1 = {  # per kanal lapis umum: CKPN, DSO, porsi kena PPN
 CR: (.015, 30, 1), CP: (.01, 45, 1), CK: (0, 30, 1), SW_: (.01, 30, 1), PM: (0, 60, 1)}
KOMISI = {CP: .01}
LISTING = {CR: 5000000}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
STOK2 = {SEM: (480, 1290000), AGR: (3500, 245000), ADM: (12000, 26000), BES: (70000, 13400)}
WIP2 = {PS: 25000000, PP: 20000000}
FG2 = {PS: (180, 5100000), PP: (300, 2100000)}
STOK7 = {GR: (2000, 7700)}
# kontrak gedung sedang berjalan (sekitar 70%); kontrak infrastruktur belum ada
K0 = dict(EV_KUM=11300000000, BIAYA_KUM=12400000000, PDPT_KUM=14390000000, TERMIN_KUM=13260000000, UM_DITERIMA=1950000000,
          PROVISI_PEML=120000000)
PIUTANG0 = {CR: 7100000000, CP: 3000000000, CK: 0, SW_: 1800000000, PM: 0}
O = dict(kas=6000000000, prepaid=12000000, akrual=150000000, utang_bahan=8000000000, utang_lain=400000000, um_pemasok=90000000, imbalan=700000000,
         ppn=420000000, pph=150000000, tangguhan=15000000, provisi=30000000, modal=8000000000, ki=8000000000, rk=2000000000,
         gaji={'LANGSUNG': 40000000, 'TIDAK_LANGSUNG': 15000000, 'STAF_PABRIK': 25000000, 'JUAL': 9000000, 'UMUM': 18000000},
         bpjs={'LANGSUNG': 11000000, 'TIDAK_LANGSUNG': 4000000, 'STAF_PABRIK': 7000000, 'JUAL': 2500000, 'UMUM': 5000000},
         thr={'LANGSUNG': 140000000, 'TIDAK_LANGSUNG': 64000000, 'STAF_PABRIK': 80000000, 'JUAL': 45000000, 'UMUM': 85000000},
         bonus={'LANGSUNG': 80000000, 'TIDAK_LANGSUNG': 35000000, 'STAF_PABRIK': 90000000, 'JUAL': 50000000, 'UMUM': 95000000})

# harga beli elemen di kontrak = HPP per unit plant (lihat kepala berkas); dibaca dari keluaran mesin bila ada
HARGA_ELEMEN = {ELS: [5200000] * 3, ELP: [2200000] * 3}
_hasil = OUT + '/keluaran/hasil.csv'
if os.path.exists(_hasil) and '--awal' not in sys.argv:
    for r in csv.DictReader(open(_hasil, encoding='utf-8')):
        if r['id'] == E2 + 'HPP_UNIT' and r['nilai'] not in ('', 'GALAT'):
            m = {PS: ELS, PP: ELP}.get(r['indeks'][2:])
            if m: HARGA_ELEMEN[m][T.index(r['periode'])] = D(r['nilai'])


# ================================================================== tulis
def num(v):
    if isinstance(v, D): return format(v, 'f')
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

# anggota PER LINGKUP. Kanal lapis umum = gabungan kanal kedua engine.
ang = [['c', 'L1', c, ''] for c in C2 + C7]
ang += [['p', 'E2', p, ''] for p in P2] + [['c', 'E2', c, ''] for c in C2] + [['s', 'E2', s, f'L2.E2.BASIS_UPAH={BASIS2[s]}'] for s in S2]
ang += [['m', 'E2', m, ''] for m in M2] + [['j', 'E2', j, ''] for j in J2] + [['g', 'E2', g, ''] for g in G2]
ang += [['r', 'E7', r, ''] for r in R7] + [['i', 'E7', i, f'L2.E7.BASIS_UPAH={BASIS7[i]}'] for i in I7] + [['c', 'E7', c, ''] for c in C7]
ang += [['m', 'E7', m, ''] for m in M7] + [['s', 'E7', s, ''] for s in S7] + [['g', 'E7', g, ''] for g in G7]
for r in csv.DictReader(open(ASAL + '/anggota.csv')):
    if r['dimensi'] in 'kudalf': ang.append([r['dimensi'], r['lingkup'], GANTI.get(r['anggota'], r['anggota']), ren(r['atribut'])])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

IS = []
def add(i, x, per, v): IS.append([i, x, per, v if isinstance(v, str) else num(v)])
def addt(i, x, vs):
    if not isinstance(vs, list): vs = [vs] * len(T)
    if len(set(vs)) == 1: add(i, x, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v != 0: add(i, x, t, v)

# lapis umum dari OPS-46: anggota dinamai ulang, besaran disesuaikan; baris berkanal ditulis ulang
for r in csv.DictReader(open(ASAL + '/isian.csv')):
    if not r['id'].startswith('L1.') or 'c=' in r['indeks']: continue
    x = ren(r['indeks']); k = (r['id'], x)
    add(r['id'], x, r['periode'], L1_UBAH.get(k, r['nilai']))
for c, (ck, dso, ppn) in KANAL_L1.items():
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)
for c, v in KOMISI.items(): add('L1.8.KOMISI_PCT', ix(c=c), '*', v)
for c, v in LISTING.items(): add('L1.8.LISTING', ix(c=c), '*', v)

# ---------- E2 (plant) dan lapis khususnya: isi pada lapis paling khusus
add(K + 'PORSI_BERSAMA_E2', '', '*', PORSI_BERSAMA2); add(K + 'PORSI_INTERNAL_PASOK', '', '*', PORSI_INTERNAL_PASOK)
for s in S2:
    add(K + 'LINI', ix(s=s), '*', LINI[s]); add(K + 'KAP_PER_JAM', ix(s=s), '*', KAP[s]); add(K + 'SHIFT_HARI', ix(s=s), '*', SHIFT[s])
    add(K + 'JAM_PER_SHIFT', ix(s=s), '*', JAM_SHIFT[s]); add(K + 'HENTI_STASIUN', ix(s=s), '*', HENTI[s]); add(K + 'ORANG_PER_LINI', ix(s=s), '*', ORANG[s])
    add(K + 'BASIS_UPAH', ix(s=s), '*', BASIS2[s])
for (p, s), v in JM.items(): add(K + 'JAM_MESIN_UNIT', ix(p=p, s=s), '*', v)
for (p, s), v in JO.items(): add(K + 'JAM_ORANG_UNIT', ix(p=p, s=s), '*', v)
for p, vs in M3_DIMINTA.items():
    addt(K + 'M3_DIMINTA', ix(p=p, c=CR), vs); add(K + 'TOLAK_PCT', ix(p=p, c=CR), '*', TOLAK[p])
for (p, c), v in HARGA_MUTU.items(): add(K + 'HARGA_MUTU', ix(p=p, c=c), '*', v)
for (p, c), v in DISKON_MUTU.items(): add(K + 'DISKON_MUTU', ix(p=p, c=c), '*', v)
for (p, c), v in KLAIM_MUTU.items(): add(K + 'KLAIM_MUTU', ix(p=p, c=c), '*', v)
for p, v in KEMBALI.items(): add(K + 'KEMBALI_PCT', ix(p=p), '*', v)
for p, v in REJECT_CETAK.items(): add(K + 'REJECT_CETAK', ix(p=p), '*', v)
for p, v in REJECT_UJI.items(): add(K + 'REJECT_UJI', ix(p=p), '*', v)
for p, v in DIO_YARD.items(): add(K + 'DIO_YARD', ix(p=p), '*', v)
for p, v in HAPUS_YARD.items(): add(K + 'HAPUS_YARD', ix(p=p), '*', v)
for p, d in MIX.items():
    for m, v in d.items(): add(K + 'MIX_DESIGN', ix(p=p, m=m), '*', v)
for m in M2:
    add(K + 'VARIAN_BAHAN', ix(m=m), '*', VARIAN[m]); addt(K + 'HARGA_BELI', ix(m=m), HARGA_BELI[m]); add(K + 'HARI_STOK_BAHAN', ix(m=m), '*', HARI_STOK[m])
for (p, s, j), v in ENERGI.items(): add(K + 'ENERGI_UNIT', ix(p=p, s=s, j=j), '*', v)
for j, v in HARGA_ENERGI.items(): add(K + 'HARGA_ENERGI', ix(j=j), '*', v)
for c, v in KIRIM.items(): add(K + 'KIRIM_PER_M3', ix(c=c), '*', v)
for p, vs in UNIT_PUTUS.items(): addt(K + 'UNIT_PUTUS', ix(p=p), vs)
# engine E2 tanpa baris lapis khusus
for s, v in SHIFT_CAD.items(): add(E2 + 'SHIFT_CADANGAN', ix(s=s), '*', v)
for s, v in BIAYA_SHIFT.items(): add(E2 + 'BIAYA_SHIFT_DASAR', ix(s=s), '*', v)
for s, v in BORONG2.items(): add(E2 + 'TARIF_BORONG', ix(s=s), '*', v)
for p in P2:
    for s in S2:
        if (p, s) in TIDAK_LEWAT2: add(E2 + 'TIDAK_LEWAT', ix(p=p, s=s), '*', 'YA')
add(E2 + 'HC_HARIAN', '', '*', HC_HARIAN2); add(E2 + 'KAP_NORMAL', '', '*', KAP_NORMAL2)
for p, v in HARI_WIP.items(): add(E2 + 'HARI_WIP', ix(p=p), '*', v)
for p, v in LUAS2.items(): add(E2 + 'LUAS_PRODUK', ix(p=p), '*', v)
for g, v in POOL2_DASAR.items(): add(E2 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL2_TARIF.items(): add(E2 + f'POOL_{g}_TARIF', '', '*', v)
for g, v in POOL2_VAR.items(): add(E2 + 'POOL_VAR_PCT', ix(g=g), '*', v)

# ---------- E7 (kontrak pasang) dan lapis khususnya
add(K + 'PORSI_BERSAMA_E7', '', '*', PORSI_BERSAMA7)
for (r, i), v in VOL_PASANG.items(): add(K + 'VOL_PASANG', ix(r=r, i=i), '*', v)
for (i, m), v in KOEF.items(): add(K + 'KOEF_ELEMEN', ix(i=i, m=m), '*', v)
add(K + 'HARGA_GROUT', '', '*', HARGA_GROUT)
for (r, i), v in RAP_PASANG.items(): add(K + 'RAP_PASANG', ix(r=r, i=i), '*', v)
for (r, i), v in RAP_ALAT.items(): add(K + 'RAP_ALAT_PASANG', ix(r=r, i=i), '*', v)
for r in R7:
    add(K + 'RAP_OVH_PASANG', ix(r=r), '*', RAP_OVH[r]); add(K + 'MARKUP_KONTRAK', ix(r=r), '*', MARKUP[r])
    add(K + 'BULAN_TTD', ix(r=r), '*', BULAN_TTD[r]); add(K + 'BULAN_SERAH', ix(r=r), '*', BULAN_SERAH[r])
    addt(K + 'PORSI_TERMIN', ix(r=r), TERMIN[r]); add(K + 'PORSI_RETENSI', ix(r=r), '*', RETENSI[r])
for (r, i), vs in KURVA.items(): addt(K + 'PORSI_PASANG_BULAN', ix(r=r, i=i), vs)
for (r, i), (pc, h) in SUBKON.items(): add(K + 'PORSI_SUBKON_PASANG', ix(r=r, i=i), '*', pc); add(K + 'HARGA_SUBKON_PASANG', ix(r=r, i=i), '*', h)
# engine E7 tanpa baris lapis khusus
add(E7 + 'PEMILIK', ix(r=KG), '*', SW_); add(E7 + 'PEMILIK', ix(r=KI), '*', PM)
for r, v in NILAI_LANGSUNG.items(): add(E7 + 'NILAI_KONTRAK_LANGSUNG', ix(r=r), '*', v)
for r, v in DISKON_NEGO.items(): add(E7 + 'DISKON_NEGO', ix(r=r), '*', v)
for r, v in UM_PCT.items(): add(E7 + 'UM_PCT', ix(r=r), '*', v)
for r, v in GARANSI7.items(): add(E7 + 'GARANSI_PCT', ix(r=r), '*', v)
for (r, t), v in BIAYA_PERBAIKAN.items(): add(E7 + 'BIAYA_PERBAIKAN', ix(r=r), t, v)
for r, v in OVERRUN.items(): add(E7 + 'OVERRUN_SISA', ix(r=r), '*', v)
for (r, t), v in MOBIL_DEMOB.items(): add(E7 + 'MOBIL_DEMOB', ix(r=r), t, v)
for (r, i, t), v in VOL_VO.items(): add(E7 + 'VOL_VO', ix(r=r, i=i), t, v)
for r, v in VO_SAH.items(): add(E7 + 'VO_SAH_PCT', ix(r=r), '*', v)
for c, d in TENDER.items():
    addt(E7 + 'NILAI_DITAWAR', ix(c=c), [int(v) for v in d['DITAWAR']]); addt(E7 + 'NILAI_DILEWATI', ix(c=c), [int(v) for v in d['DILEWATI']])
    add(E7 + 'WIN_RATE', ix(c=c), '*', d['WIN']); add(E7 + 'TARIF_TELAAH', ix(c=c), '*', d['TELAAH']); add(E7 + 'TARIF_AWAL', ix(c=c), '*', d['AWAL'])
for s in S7:
    add(E7 + 'UNIT_SD', ix(s=s), '*', UNIT_SD[s]); add(E7 + 'SHIFT', ix(s=s), '*', SHIFT7[s]); add(E7 + 'JAM_SHIFT', ix(s=s), '*', JAM_SHIFT7[s])
    if s in HENTI7: add(E7 + 'HENTI_PCT', ix(s=s), '*', HENTI7[s])
for (i, s), v in JAM_SD.items(): add(E7 + 'JAM_SD_UNIT', ix(i=i, s=s), '*', v)
for s, (pc, tr) in SEWA.items(): add(E7 + 'PORSI_SEWA', ix(s=s), '*', pc); add(E7 + 'TARIF_SEWA', ix(s=s), '*', tr)
add(E7 + 'JAM_HARI_ORANG', '', '*', JAM_HARI_ORANG); add(E7 + 'HC_HARIAN', '', '*', HC_HARIAN7)
for i, v in JO7.items(): add(E7 + 'JAM_ORANG_UNIT', ix(i=i), '*', v)
for i, v in BORONG7.items(): add(E7 + 'TARIF_BORONG', ix(i=i), '*', v)
for i in I7: add(E7 + 'BASIS_UPAH', ix(i=i), '*', BASIS7[i])
for g, v in POOL7_DASAR.items(): add(E7 + f'POOL_{g}_DASAR', '', '*', v)
for g, v in POOL7_TARIF.items(): addt(E7 + f'POOL_{g}_TARIF', '', v)
for g, v in POOL7_VAR.items(): add(E7 + 'POOL_VAR_PCT', ix(g=g), '*', v)
add(E7 + 'KAP_NORMAL', '', '*', KAP_NORMAL7)
for r, vs in LUAS7.items(): addt(E7 + 'LUAS_LOKASI', ix(r=r), vs)
for m, v in HARGA_LOKAL7.items(): add(E7 + 'HARGA_LOKAL', ix(m=m), '*', v)
for m, vs in HARGA_ELEMEN.items(): addt(E7 + 'HARGA_LOKAL', ix(m=m), vs)        # celah: tanpa pengisi registry, lihat kepala berkas
for m, v in DIO7.items(): add(E7 + 'DIO_BAHAN', ix(m=m), '*', v)
for m, v in USANG7.items(): add(E7 + 'USANG_BAHAN_PCT', ix(m=m), '*', v)
for m, v in SELISIH7.items(): add(E7 + 'SELISIH_PAKAI', ix(m=m), '*', v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo_awal dan tb_awal
SA = []
def sa(i, x, v): SA.append([i, x, num(v)])
ckpn = {c: F(PIUTANG0[c]) * F(str(KANAL_L1[c][0])) for c in PIUTANG0}
sa('L1.15.KAS', '', O['kas'])
for c in C2 + C7:
    sa('L1.14.PIUTANG', ix(c=c), PIUTANG0[c]); sa('L1.14.CKPN_SALDO', ix(c=c), ckpn[c]); sa('L1.14.UM_PELANGGAN', ix(c=c), 0)
for m, (q, h) in STOK2.items(): sa(E2 + 'STOK_UNIT', ix(m=m), q); sa(E2 + 'SALDO_BAHAN', ix(m=m), q * h)
for p in P2:
    sa(E2 + 'SALDO_WIP', ix(p=p), WIP2.get(p, 0)); q, h = FG2.get(p, (0, 0)); sa(E2 + 'STOK_JADI_UNIT', ix(p=p), q); sa(E2 + 'SALDO_JADI', ix(p=p), q * h)
for m in M7:
    q, h = STOK7.get(m, (0, 0)); sa(E7 + 'STOK_UNIT', ix(m=m), q); sa(E7 + 'SALDO_MATERIAL', ix(m=m), q * h); sa(E7 + 'CAD_USANG_BAHAN', ix(m=m), 0)
# kontrak gedung berjalan
um_potong = F(K0['TERMIN_KUM']) * F(str(UM_PCT[KG]))
ret0 = F(K0['TERMIN_KUM']) * F(str(RETENSI[KG]))
neto0 = F(K0['PDPT_KUM']) - K0['TERMIN_KUM']
E7_0 = {KG: dict(VO_SAH_KUM=0, BUKU_PESANAN=F(NILAI_LANGSUNG[KG]) - K0['PDPT_KUM'], EV_KUM=K0['EV_KUM'], BIAYA_KUM=K0['BIAYA_KUM'], PDPT_KUM=K0['PDPT_KUM'],
                 TERMIN_KUM=K0['TERMIN_KUM'], UM_SALDO=F(K0['UM_DITERIMA']) - um_potong, RETENSI_SALDO=ret0, NETO_KONTRAK=neto0, ASET_KONTRAK=max(neto0, 0),
                 LIAB_KONTRAK=max(-neto0, 0), PROVISI_PEML=K0['PROVISI_PEML'], RUGI_KONTRAK_SALDO=0)}
for r in R7:
    for k_, v in E7_0.get(r, {k_: 0 for k_ in E7_0[KG]}).items(): sa(E7 + k_, ix(r=r), v)
for (r, i), v in KURVA0.items(): sa(E7 + 'KURVA_S_KUM', ix(r=r, i=i), v)
ASET = [a for t, _, a, _ in ang if t == 'a']
isi = {(r[0], r[1]): r[3] for r in IS}
harga = {a: F(isi.get(('L1.11.HARGA_AWAL', ix(a=a)), 0)) for a in ASET}
akum = {a: F(isi.get(('L1.11.AKUM_AWAL', ix(a=a)), 0)) for a in ASET}
for a in ASET: sa('L1.11.HARGA', ix(a=a), harga[a]); sa('L1.11.AKUM', ix(a=a), akum[a]); sa('L1.11.ADP', ix(a=a), 0)
sa('L1.12.PINJAMAN', ix(f='kredit investasi'), O['ki']); sa('L1.12.PINJAMAN', ix(f='rekening koran'), O['rk'])
sa('L1.12.ROU', ix(l='lahan yard sewaan'), 0); sa('L1.12.LIAB_SEWA', ix(l='lahan yard sewaan'), 0)
sa('L1.12.PREPAID_SALDO', '', O['prepaid']); sa('L1.12.AKRUAL', '', O['akrual']); sa('L1.12.PROVISI', '', O['provisi'])
sa('L1.14.UTANG_BAHAN', '', O['utang_bahan']); sa('L1.14.UTANG_LAIN', '', O['utang_lain']); sa('L1.14.UM_PEMASOK', '', O['um_pemasok'])
KK = ['LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK', 'JUAL', 'UMUM']
for k_ in KK:
    sa('L1.9.UTANG_GAJI', ix(k=k_), O['gaji'][k_]); sa('L1.9.UTANG_BPJS', ix(k=k_), O['bpjs'][k_])
    sa('L1.9.UTANG_THR', ix(k=k_), O['thr'][k_]); sa('L1.9.UTANG_BONUS', ix(k=k_), O['bonus'][k_])
sa('L1.9.LIAB_IMBALAN', '', O['imbalan']); sa('L1.13.SALDO_PPN', '', O['ppn']); sa('L1.13.UTANG_PPH', '', O['pph'])
sa('L1.13.PAJAK_TANGGUHAN_SALDO', '', O['tangguhan']); sa('L1.13.MODAL', '', O['modal'])
jml = lambda d: sum(F(q) * F(h) for q, h in d.values())
e7 = E7_0[KG]
TB0 = [('KAS', O['kas']), ('PIUTANG', sum(PIUTANG0.values())), ('CKPN', -sum(ckpn.values())), ('UM_BELI', O['um_pemasok']), ('PREPAID', O['prepaid']),
       ('PERS_BAHAN', jml(STOK2)), ('PERS_WIP', sum(WIP2.values())), ('PERS_JADI', jml(FG2)), ('PERS_MATERIAL', jml(STOK7)),
       ('ASET_KONTRAK', e7['ASET_KONTRAK']), ('PIUTANG_RETENSI', e7['RETENSI_SALDO']),
       ('ASET_TETAP', sum(harga.values())), ('AKUM', -sum(akum.values())), ('ASET_PAJAK_TANGGUHAN', O['tangguhan']),
       ('UTANG_USAHA', -O['utang_bahan']), ('UTANG_LAIN', -O['utang_lain']), ('AKRUAL', -O['akrual']),
       ('UTANG_THR', -sum(O['thr'].values())), ('UTANG_GAJI', -sum(O['gaji'].values())), ('UTANG_BPJS', -sum(O['bpjs'].values())),
       ('UTANG_BONUS', -sum(O['bonus'].values())), ('LIAB_IMBALAN', -O['imbalan']), ('UTANG_PPH', -O['pph']), ('UTANG_PPN', -O['ppn']),
       ('UTANG_BANK', -(O['ki'] + O['rk'])), ('PROVISI', -O['provisi']), ('LIAB_KONTRAK', -e7['LIAB_KONTRAK']), ('UM_KONTRAK', -e7['UM_SALDO']),
       ('PROVISI_PEMELIHARAAN', -e7['PROVISI_PEML']), ('PROVISI_RUGI_KONTRAK', 0), ('MODAL', -O['modal'])]
laba = sum(F(v) for _, v in TB0)                     # saldo laba ditahan = penyeimbang neraca pembuka
assert laba > 0, laba
TB0.append(('SALDO_LABA', -laba))
sa('L1.13.SALDO_LABA', '', laba); sa('L1.13.AKUM_OCI', '', 0)
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ------------------------------------------------------------------ pemeriksaan berkas
assert sum(F(v) for _, v in TB0) == 0
mapsa = {'L1.15.KAS': 'KAS', 'L1.14.PIUTANG': 'PIUTANG', 'L1.14.CKPN_SALDO': 'CKPN', 'L1.11.HARGA': 'ASET_TETAP', 'L1.11.AKUM': 'AKUM', 'L1.12.PINJAMAN': 'UTANG_BANK',
         'L1.12.PREPAID_SALDO': 'PREPAID', 'L1.12.AKRUAL': 'AKRUAL', 'L1.12.PROVISI': 'PROVISI', 'L1.14.UTANG_BAHAN': 'UTANG_USAHA', 'L1.14.UTANG_LAIN': 'UTANG_LAIN',
         'L1.14.UM_PEMASOK': 'UM_BELI', 'L1.9.UTANG_GAJI': 'UTANG_GAJI', 'L1.9.UTANG_BPJS': 'UTANG_BPJS', 'L1.9.UTANG_THR': 'UTANG_THR', 'L1.9.UTANG_BONUS': 'UTANG_BONUS',
         'L1.9.LIAB_IMBALAN': 'LIAB_IMBALAN', 'L1.13.SALDO_PPN': 'UTANG_PPN', 'L1.13.UTANG_PPH': 'UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO': 'ASET_PAJAK_TANGGUHAN',
         'L1.13.MODAL': 'MODAL', 'L1.13.SALDO_LABA': 'SALDO_LABA',
         E2 + 'SALDO_BAHAN': 'PERS_BAHAN', E2 + 'SALDO_WIP': 'PERS_WIP', E2 + 'SALDO_JADI': 'PERS_JADI', E7 + 'SALDO_MATERIAL': 'PERS_MATERIAL',
         E7 + 'ASET_KONTRAK': 'ASET_KONTRAK', E7 + 'RETENSI_SALDO': 'PIUTANG_RETENSI', E7 + 'LIAB_KONTRAK': 'LIAB_KONTRAK', E7 + 'UM_SALDO': 'UM_KONTRAK',
         E7 + 'PROVISI_PEML': 'PROVISI_PEMELIHARAAN', E7 + 'RUGI_KONTRAK_SALDO': 'PROVISI_RUGI_KONTRAK'}
bukan_akun = {E2 + 'STOK_UNIT', E2 + 'STOK_JADI_UNIT', E7 + 'STOK_UNIT', E7 + 'KURVA_S_KUM'} | {E7 + x for x in 'VO_SAH_KUM BUKU_PESANAN EV_KUM BIAYA_KUM PDPT_KUM TERMIN_KUM NETO_KONTRAK'.split()}
jmlsa = {}
for i, x, v in SA:
    if i in mapsa: jmlsa[mapsa[i]] = jmlsa.get(mapsa[i], 0) + F(v)
    else: assert F(v) == 0 or i in bukan_akun, i
for a, v in TB0: assert abs(jmlsa.get(a, 0)) == abs(F(v)), (a, jmlsa.get(a), v)
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
# DAFTAR-INPUT.csv dibuat sebelum rute produk; baris ASUMSI baru di salinan paket (mis. L2.E2.TIDAK_LEWAT) dibaca dari registry paket
for f in sorted(os.listdir(OUT + '/paket')):
    if f.startswith('registry-') and f.endswith('.csv'):
        for r in csv.DictReader(open(OUT + '/paket/' + f, encoding='utf-8')):
            if r['tipe'] == 'ASUMSI' and r['id'] not in di: di[r['id']] = r
for i, x, per, v in IS:
    assert i in di, i
    dims = [d for d in di[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
    assert di[i]['tipe'] == 'ASUMSI' or i.startswith('L1.11.'), (i, di[i]['tipe'])
ps = {r['id']: r for r in rd('POS-SALDO.csv')}
for i, x, v in SA:
    dims = [d for d in ps[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
# lapis paling khusus: tidak ada sel engine yang diisi padahal punya pengisi lapis 3
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-47.csv', encoding='utf-8')))
isi_engine = {(i, x) for i, x, _, _ in IS if i.startswith('L2.E')}
for r in reg:
    if r['tipe'] == 'DIMENSI' or not r['masuk_ke']: continue
    mm = re.match(r'(L2\.E\d+\.\w+)(?:\[(.*)\])?', r['masuk_ke']); tid, sel = mm.group(1), mm.group(2) or ''
    tetap = dict(kv.split('=', 1) for kv in sel.split(',') if '=' in kv)
    for i, x in isi_engine:
        if i != tid: continue
        dx = dict(kv.split('=', 1) for kv in x.split('|') if kv)
        assert not all(dx.get(k_) == v for k_, v in tetap.items()), ('isi di lapis 3', i, x, r['id'])
# generik: tidak ada nama tempat atau merek di anggota
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0), '| saldo laba pembuka', num(laba))
print('harga elemen di kontrak:', {m: [num(v) if not isinstance(v, D) else str(round(v, 2)) for v in vs] for m, vs in HARGA_ELEMEN.items()})
