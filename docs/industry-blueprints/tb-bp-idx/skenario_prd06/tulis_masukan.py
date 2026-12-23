# Menulis masukan REKAAN PRD-06 (peternakan ayam terpadu rekaan: layer petelur, pullet pengganti, broiler mandiri dan kemitraan),
# tiga bulan BP Jan-Mar 2027. Lapis umum berangkat dari masukan PRD-07 (disalin, anggota dan besaran disesuaikan);
# isian engine E4 dan lapis khusus ditulis baru. Paket ini TIDAK punya kunci hitung tangan. Pakai: python3 -I tulis_masukan.py
import csv, os, re
from fractions import Fraction as F

ASAL = '/home/claude/backtest/PRD-07/masukan'
OUT = '/home/claude/backtest/PRD-06'
MAS = OUT + '/masukan'
T = ['2027-01', '2027-02', '2027-03']
K3, E = 'L3.PRD06.', 'L2.E4.'

# ------------------------------------------------------------------ anggota (nama mengikuti catatan DIMENSI L3; dirujuk rumus lapis 3)
LB, LP, BM, BK = 'flok layer berjalan', 'flok layer pengganti', 'flok broiler mandiri', 'flok broiler kemitraan'
H = [LB, LP, BM, BK]
KP, KL, KB = 'kandang pullet', 'kandang layer', 'kandang broiler'
S = [KP, KL, KB]
TB_, TS, TK, TR, AH, AA = 'telur grade besar', 'telur grade sedang', 'telur grade kecil', 'telur retak dan reject', 'ayam hidup broiler', 'ayam afkir layer'
P = [TB_, TS, TK, TR, AH, AA]
CA, CR, CI, CP = 'agen dan pedagang telur', 'ritel modern', 'industri dan horeka', 'pengepul dan rumah potong ayam'
C = [CA, CR, CI, CP]
PP, PL, PB, VK, OB, DS, SK = 'pakan pullet', 'pakan layer', 'pakan broiler', 'vaksin', 'obat dan vitamin', 'desinfektan dan sanitasi', 'sekam dan litter'
M = [PP, PL, PB, VK, OB, DS, SK]
PAKAN = [PP, PL, PB]
G = ['SDM tidak langsung', 'staf farm', 'penyusutan kandang', 'listrik dan air kandang', 'pemeliharaan kandang', 'sanitasi dan biosekuriti',
     'rumah tangga farm', 'laboratorium kesehatan', 'asuransi ternak']                      # urutan SUSUN_g engine
GANTI = {'mesin perah baru': 'mesin grading telur baru', 'lahan hijauan': 'lahan kandang sewaan'}

# ------------------------------------------------------------------ populasi dan pertumbuhan (per bulan bila daftar)
MASUK = {LP: [0, 1500, 0], BM: [20000, 13000, 24000], BK: [14000, 13000, 15000]}          # broiler mandiri Feb: kandang istirahat sebagian
MATI_TIBA = {LP: .002, BM: .005, BK: .006}
BOBOT_MASUK_G = {LP: 1450, BM: 42, BK: 42}                                                 # pullet siap pindah; DOC
UMUR_MASUK = {LP: 129}                                                                     # kosong untuk DOC (catatan registry)
HARGA_MASUK = {LP: 78000, BM: [6600, 6300, 7000], BK: [6600, 6300, 7000]}
ADG_G = {LB: 1, LP: 10, BM: 60, BK: 58}
MORT = {LB: .006, LP: .004, BM: .03, BK: .035}
CULL = {LB: .01, LP: .006, BM: .005, BK: .005}
PANEN = {LB: [.02, .02, .15], BM: [.47, .55, .46], BK: [.46, .52, .47]}                    # afkir layer bertahap, panen broiler
PORSI_BULAN = {LB: .5, LP: .5, BM: [.95, 1, .95], BK: [.95, 1, .95]}
PORSI_KAPITAL = {LP: [1, .9, .6], BM: 1, BK: 1}                                            # layer berjalan berproduksi: kosong
FASE = {LB: .97, LP: [0, .1, .4]}
HDP = {LB: [.82, .815, .805], LP: [0, .3, .5]}
HDP_STD = {LB: [.81, .805, .8], LP: [0, .3, .5]}
BERAT_TELUR_G = {LB: 63, LP: 50}
UMUR_AFKIR = {LB: 640, LP: 640}
BAURAN_GRADE = {LB: {TB_: .38, TS: .40, TK: .14, TR: .08}, LP: {TB_: .05, TS: .30, TK: .55, TR: .10}}
BAURAN_PANEN = {LB: {AA: 1}, BM: {AH: 1}, BK: {AH: 1}}
KANDANG_FLOK = {LB: [KL, KL, KL], LP: [KP, KP, KL], BM: [KB, KB, KB]}                    # kemitraan: kandang plasma, di luar kandang sendiri
LUAS = {LB: 4800, LP: 900, BM: 2000}
JO = {LB: .0012, LP: .001, BM: .0015, BK: .0002}                                           # kemitraan: jam penyuluh teknis saja
NW = {BM: (21000, .02, .5)}                                                                 # harga wajar per kg, biaya menjual, porsi NW
TARIF_PLASMA = {BK: 1800}
HARI_BAYAR_PLASMA = 14
AFKIR_JUAL = {LB: (.9, 20000), LP: (.9, 20000), BM: (.5, 12000), BK: (.5, 12000)}

# ------------------------------------------------------------------ kandang dan SDM kandang
JML_KDG = {KP: 2, KL: 10, KB: 2}
KAP_KDG = {KP: 4000, KL: 4000, KB: 12000}
HARI_KOSONG = {KP: 0, KL: 0, KB: 3}
ORANG_KDG = {KP: 1, KL: 1.5, KB: 2}
JAM_ORANG_HARI = {KP: 7, KL: 7, KB: 7}
HC_HARIAN = 4
UPAH_BORONG = {KP: 15, KB: 25}                                                             # kandang layer: kosong
KAP_NORMAL = .75

# ------------------------------------------------------------------ pakan dan OVK
PAKAN_G = {(LB, PL): [110, 110, 111], (LP, PP): [72, 74, 30], (LP, PL): [0, 0, 75], (BM, PB): 85, (BK, PB): 85}
OVK = {(LB, VK): .01, (LP, VK): .012, (BM, VK): .005, (BK, VK): .005,
       (LB, OB): .05, (LP, OB): .06, (BM, OB): .08, (BK, OB): .08,
       (LB, DS): .0002, (LP, DS): .0002, (BM, DS): .0004, (BK, DS): .0003,
       (LP, SK): .004, (BM, SK): .03, (BK, SK): .03}
DOSIS = {(LP, VK): 1, (BM, VK): 2, (BK, VK): 2, (BM, OB): 1, (BK, OB): 1}
SELISIH = {PL: .02, PB: .015, PP: .02, OB: .03}
HARGA_BHN = {PP: 7400, PL: [7000, 7150, 7250], PB: [8200, 8200, 8350], VK: 350, OB: 150, DS: 25000, SK: 1000}
DIO_BHN = {PP: 7, PL: 7, PB: 7, VK: 30, OB: 30, DS: 30, SK: 10}

# ------------------------------------------------------------------ penjualan
HARGA = {  # (p, c): Rp/kg per bulan
 (TB_, CA): [27500, 27500, 28500], (TB_, CR): [30000, 30000, 31000],
 (TS, CA): [26500, 26500, 27500], (TS, CR): [29000, 29000, 30000],
 (TK, CA): [24500, 24500, 25500], (TK, CI): [24000, 24000, 25000],
 (TR, CI): [16000, 16000, 16500],
 (AH, CP): [21500, 22000, 23000], (AH, CI): [23000, 23500, 24500],
 (AA, CP): [21000, 20500, 22500]}
PORSI_KANAL = {(TB_, CA): .6, (TB_, CR): .4, (TS, CA): .7, (TS, CR): .3, (TK, CA): .6, (TK, CI): .4, (TR, CI): 1,
               (AH, CP): .85, (AH, CI): .15, (AA, CP): 1}
DISKON = {(TB_, CR): .05, (TS, CR): .05, (AH, CI): .02}
KLAIM = {(TB_, CR): .01, (TS, CR): .01}
RETUR = {(TB_, CR): .01, (TS, CR): .01}
BEBAN_JUAL_LAIN = {CR: 2500000}
UMUR_STOK = {TB_: 4, TS: 4, TK: 4, TR: 2, AH: 0, AA: 0}
SUSUT_STOK = {TB_: .01, TS: .01, TK: .01, TR: .02}

# ------------------------------------------------------------------ overhead peternakan
POOL_DASAR = {'LISTRIK': 10000000, 'PEML_KDG': 7000000, 'SANITASI': 5000000, 'RT_FARM': 4000000, 'LAB_KESEHATAN': 3500000, 'ASURANSI_TERNAK': 4500000}
POOL_TARIF = {'LISTRIK': [20, 20, 20], 'SANITASI': [8, 0, 8]}                              # per ekor-hari; sanitasi Feb kosong
POOL_VAR = {'SDM tidak langsung': .2, 'listrik dan air kandang': .5, 'sanitasi dan biosekuriti': .4}

# ------------------------------------------------------------------ lapis umum: penyesuaian terhadap PRD-07
L1_UBAH = {
 ('L1.9.HC_DASAR', 'k=LANGSUNG'): 20, ('L1.9.GAJI_POKOK', 'k=LANGSUNG'): 3400000, ('L1.9.TUNJANGAN', 'k=LANGSUNG'): 300000,
 ('L1.9.HC_DASAR', 'k=TIDAK_LANGSUNG'): 3, ('L1.9.HC_DASAR', 'k=STAF_PABRIK'): 3, ('L1.9.HC_DASAR', 'k=JUAL'): 3, ('L1.9.HC_DASAR', 'k=UMUM'): 5,
 ('L1.9.TARIF_JAM_HARIAN', ''): 15000,
 ('L1.8.PROMOSI_DASAR', ''): 3000000,
 ('L1.11.HARGA_AWAL', 'a=kandang dan instalasi farm'): 4200000000, ('L1.11.AKUM_AWAL', 'a=kandang dan instalasi farm'): 1050000000,
 ('L1.13.PORSI_PPN_MASUKAN', ''): 0,
 ('L1.12.KAS_MIN', ''): 350000000,
}
KANAL_L1 = {  # per kanal: kirim per kg, komisi, listing per bulan, CKPN, DSO, porsi kena PPN (telur dan ayam hidup dibebaskan PPN)
 CA: (150, .01, 0, .005, 7, 0), CR: (450, 0, 2000000, .01, 30, 0), CI: (250, 0, 0, .01, 21, 0), CP: (0, .005, 0, .005, 3, 0)}
UM_PELANGGAN = {CR: [6000000, 8000000, 4000000]}

# ------------------------------------------------------------------ saldo pembuka 31 Des 2026
FLOK0 = {  # h: populasi, masuk kumulatif, keluar kumulatif, umur, bobot, hasil kg kumulatif, biaya akumulasi
 LB: (30000, 33000, 2400, 450, 1.85, 580000, 600000000),
 LP: (6500, 6700, 150, 84, 1.0, 0, 6500 * 36000),
 BM: (18000, 18100, 600, 30, 1.75, 0, 18000 * 30500),
 BK: (12000, 12100, 400, 30, 1.72, 0, 12000 * 30800)}
ADJ_NW0 = {BM: 24000000}
STOK_BHN0 = {PP: (3500, 7350), PL: (25000, 6950), PB: (14000, 8150), VK: (9000, 340), OB: (120000, 148), DS: (90, 24500), SK: (6000, 950)}
STOK_HSL0 = {TB_: (4000, 21500), TS: (4400, 21000), TK: (1500, 20000), TR: (300, 12000), AH: (0, 0), AA: (0, 0)}
PIUTANG0 = {CA: 230000000, CR: 420000000, CI: 120000000, CP: 70000000}
UTANG_PLASMA0 = 16000000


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
W(MAS + '/periode.csv', ['periode', 'hari_kalender', 'status'], [r.values() for r in csv.DictReader(open(ASAL + '/periode.csv'))])

ang = [['h', 'E4', h, ''] for h in H] + [['s', 'E4', s, ''] for s in S] + [['p', 'E4', p, ''] for p in P] + [['c', 'E4', c, ''] for c in C]
ang += [['m', 'E4', m, ''] for m in M] + [['g', 'E4', g, ''] for g in G]
for r in csv.DictReader(open(ASAL + '/anggota.csv')):
    if r['dimensi'] in 'kudalf': ang.append([r['dimensi'], r['lingkup'], GANTI.get(r['anggota'], r['anggota']), r['atribut']])
W(MAS + '/anggota.csv', ['dimensi', 'lingkup', 'anggota', 'atribut'], ang)

IS = []
def add(i, x, per, v): IS.append([i, x, per, v if isinstance(v, str) else num(v)])
def addt(i, x, vs, nol=False):
    if not isinstance(vs, list): vs = [vs] * 3
    if len(set(vs)) == 1:
        if vs[0] or nol: add(i, x, '*', vs[0])
    else:
        for t, v in zip(T, vs):
            if v or nol or isinstance(v, str): add(i, x, t, v)

# lapis umum dari PRD-07: anggota dinamai ulang, besaran disesuaikan; baris berkanal ditulis ulang
for r in csv.DictReader(open(ASAL + '/isian.csv')):
    if not r['id'].startswith('L1.') or 'c=' in r['indeks']: continue
    x = ren(r['indeks']); k = (r['id'], x)
    add(r['id'], x, r['periode'], L1_UBAH.get(k, r['nilai']))
for c, (kirim, kom, lst, ck, dso, ppn) in KANAL_L1.items():
    if kirim: add('L1.8.KIRIM_UNIT', ix(c=c), '*', kirim)
    if kom: add('L1.8.KOMISI_PCT', ix(c=c), '*', kom)
    if lst: addt('L1.8.LISTING', ix(c=c), [lst] * 3)
    add('L1.14.CKPN_PCT', ix(c=c), '*', ck); add('L1.14.DSO', ix(c=c), '*', dso); add('L1.13.PORSI_KENA_PPN', ix(c=c), '*', ppn)
for c, vs in UM_PELANGGAN.items(): addt('L1.14.UM_PELANGGAN', ix(c=c), vs)

# engine E4 dan lapis khusus: isi pada lapis paling khusus
for h in H:
    if h in MASUK: addt(K3 + 'EKOR_DITERIMA', ix(h=h), MASUK[h])
    if h in MATI_TIBA: add(K3 + 'MATI_TIBA', ix(h=h), '*', MATI_TIBA[h])
    if h in BOBOT_MASUK_G: add(K3 + 'BOBOT_DOC_G', ix(h=h), '*', BOBOT_MASUK_G[h])
    if h in UMUR_MASUK: add(K3 + 'UMUR_MASUK_HARI', ix(h=h), '*', UMUR_MASUK[h])
    if h in HARGA_MASUK: addt(K3 + 'HARGA_DOC', ix(h=h), HARGA_MASUK[h])
    add(K3 + 'ADG_G', ix(h=h), '*', ADG_G[h])
    add(K3 + 'MORT_BULANAN', ix(h=h), '*', MORT[h]); add(K3 + 'CULL_BULANAN', ix(h=h), '*', CULL[h])
    if h in PANEN: addt(K3 + 'PORSI_PANEN_AFKIR', ix(h=h), PANEN[h])
    addt(E + 'PORSI_BULAN', ix(h=h), PORSI_BULAN[h])
    if h in PORSI_KAPITAL: addt(K3 + 'PORSI_KAPITAL_FASE', ix(h=h), PORSI_KAPITAL[h])
    if h in FASE: addt(K3 + 'FASE_PRODUKSI', ix(h=h), FASE[h])
    if h in HDP: addt(K3 + 'HDP', ix(h=h), HDP[h]); addt(K3 + 'HDP_STD', ix(h=h), HDP_STD[h])
    if h in BERAT_TELUR_G: add(K3 + 'BERAT_TELUR_G', ix(h=h), '*', BERAT_TELUR_G[h])
    if h in UMUR_AFKIR: add(K3 + 'UMUR_AFKIR_HARI', ix(h=h), '*', UMUR_AFKIR[h])
    for p, v in BAURAN_GRADE.get(h, {}).items(): add(K3 + 'BAURAN_GRADE', ix(h=h, p=p), '*', v)
    for p, v in BAURAN_PANEN.get(h, {}).items(): add(K3 + 'BAURAN_PANEN_PRODUK', ix(h=h, p=p), '*', v)
    if h in KANDANG_FLOK: addt(K3 + 'KANDANG_FLOK', ix(h=h), KANDANG_FLOK[h])
    if h in LUAS: add(K3 + 'LUAS_KANDANG_FLOK', ix(h=h), '*', LUAS[h])
    add(K3 + 'JAM_ORANG_EKOR_HARI_L3', ix(h=h), '*', JO[h])
    if h in NW:
        hw, bj, pn = NW[h]; add(E + 'HARGA_WAJAR', ix(h=h), '*', hw); add(E + 'BIAYA_JUAL_NW', ix(h=h), '*', bj); add(E + 'PORSI_NW', ix(h=h), '*', pn)
    if h in TARIF_PLASMA: add(K3 + 'TARIF_PLASMA_KG', ix(h=h), '*', TARIF_PLASMA[h])
    pj, ha = AFKIR_JUAL[h]; add(E + 'PORSI_AFKIR_JUAL', ix(h=h), '*', pj); add(E + 'HARGA_AFKIR', ix(h=h), '*', ha)
add(K3 + 'HARI_BAYAR_PLASMA', '', '*', HARI_BAYAR_PLASMA)
for s in S:
    add(K3 + 'JML_KANDANG', ix(s=s), '*', JML_KDG[s]); add(K3 + 'KAP_KANDANG', ix(s=s), '*', KAP_KDG[s])
    if HARI_KOSONG[s]: add(K3 + 'HARI_KOSONG_KDG', ix(s=s), '*', HARI_KOSONG[s])
    add(E + 'ORANG_PER_KANDANG', ix(s=s), '*', ORANG_KDG[s]); add(E + 'JAM_ORANG_HARI', ix(s=s), '*', JAM_ORANG_HARI[s])
    if s in UPAH_BORONG: add(K3 + 'UPAH_EKOR_HARI_TARIF', ix(s=s), '*', UPAH_BORONG[s])
add(E + 'HC_HARIAN', '', '*', HC_HARIAN)
add(E + 'KAP_NORMAL', '', '*', KAP_NORMAL)
for (h, m), vs in PAKAN_G.items(): addt(K3 + 'PAKAN_G_EKOR_HARI', ix(h=h, m=m), vs)
for (h, m), v in OVK.items(): add(K3 + 'OVK_EKOR_HARI', ix(h=h, m=m), '*', v)
for (h, m), v in DOSIS.items(): add(K3 + 'DOSIS_VAKSIN_MASUK', ix(h=h, m=m), '*', v)
for m, v in SELISIH.items(): add(E + 'SELISIH_PAKAI', ix(m=m), '*', v)
for m in PAKAN: add(E + 'TANDA_PAKAN', ix(m=m), '*', 1)
for m in M: addt(E + 'HARGA_LOKAL', ix(m=m), HARGA_BHN[m]); add(E + 'DIO_BAHAN', ix(m=m), '*', DIO_BHN[m])
for (p, c), vs in HARGA.items(): addt(K3 + 'HARGA_GRADE', ix(p=p, c=c), vs)
for (p, c), v in PORSI_KANAL.items(): add(E + 'PORSI_KANAL', ix(p=p, c=c), '*', v)
for (p, c), v in DISKON.items(): add(E + 'DISKON_PCT', ix(p=p, c=c), '*', v)
for (p, c), v in KLAIM.items(): add(E + 'KLAIM_PCT', ix(p=p, c=c), '*', v)
for (p, c), v in RETUR.items(): add(E + 'RETUR_PCT', ix(p=p, c=c), '*', v)
for c, v in BEBAN_JUAL_LAIN.items(): addt(E + 'BEBAN_JUAL_LAIN', ix(c=c), [v] * 3)
for p in P:
    if UMUR_STOK[p]: add(K3 + 'UMUR_STOK_HARI', ix(p=p), '*', UMUR_STOK[p])
    if p in SUSUT_STOK: add(K3 + 'SUSUT_STOK_PCT', ix(p=p), '*', SUSUT_STOK[p])
add(E + 'PORSI_BERSAMA', '', '*', 1)
for g, v in POOL_DASAR.items(): add(E + f'POOL_{g}_DASAR', '', '*', v)
for g, vs in POOL_TARIF.items(): addt(E + f'POOL_{g}_TARIF', '', vs)
for g, v in POOL_VAR.items(): add(E + 'POOL_VAR_PCT', ix(g=g), '*', v)
W(MAS + '/isian.csv', ['id', 'indeks', 'periode', 'nilai'], IS)

# ------------------------------------------------------------------ saldo_awal dan tb_awal
SA0 = {(r['id'], ren(r['indeks'])): r['nilai'] for r in csv.DictReader(open(ASAL + '/saldo_awal.csv'))}
SA = []
def sa(i, x, v): SA.append([i, x, num(v)])
ckpn = {c: F(PIUTANG0[c]) * F(str(KANAL_L1[c][3])) for c in C}
sa('L1.15.KAS', '', 450000000)
for c in C: sa('L1.14.PIUTANG', ix(c=c), PIUTANG0[c]); sa('L1.14.CKPN_SALDO', ix(c=c), ckpn[c])
bio = nw = 0
for h in H:
    pop, mk, kk, umur, bobot, hk, bb = FLOK0[h]
    sa(E + 'POP', ix(h=h), pop); sa(E + 'MASUK_KUM', ix(h=h), mk); sa(E + 'KELUAR_KUM', ix(h=h), kk); sa(E + 'UMUR', ix(h=h), umur)
    sa(E + 'BOBOT', ix(h=h), F(str(bobot))); sa(E + 'KG_HIDUP', ix(h=h), pop * F(str(bobot))); sa(E + 'HASIL_KG_KUM', ix(h=h), hk)
    sa(E + 'BIO_BIAYA', ix(h=h), bb); sa(E + 'ADJ_NW', ix(h=h), ADJ_NW0.get(h, 0)); bio += bb; nw += ADJ_NW0.get(h, 0)
pb = 0
for m in M:
    u, hg = STOK_BHN0[m]; sa(E + 'STOK_UNIT', ix(m=m), u); sa(E + 'SALDO_BAHAN', ix(m=m), u * hg); pb += u * hg
ph = 0
for p in P:
    kg, hg = STOK_HSL0[p]; sa(E + 'STOK_KG', ix(p=p), kg); sa(E + 'SALDO_HASIL', ix(p=p), kg * hg); ph += kg * hg
sa(E + 'UTANG_PLASMA', '', UTANG_PLASMA0)
ASET = [a for t, _, a, _ in ang if t == 'a']
isi = {(r[0], r[1]): r[3] for r in IS}
harga = {a: F(isi.get(('L1.11.HARGA_AWAL', ix(a=a)), 0)) for a in ASET}
akum = {a: F(isi.get(('L1.11.AKUM_AWAL', ix(a=a)), 0)) for a in ASET}
for a in ASET: sa('L1.11.HARGA', ix(a=a), harga[a]); sa('L1.11.AKUM', ix(a=a), akum[a]); sa('L1.11.ADP', ix(a=a), 0)
L1SA = ['L1.12.PINJAMAN', 'L1.12.ROU', 'L1.12.LIAB_SEWA', 'L1.12.PREPAID_SALDO', 'L1.12.AKRUAL', 'L1.12.PROVISI', 'L1.14.UTANG_BAHAN', 'L1.14.UTANG_LAIN',
        'L1.14.UM_PEMASOK', 'L1.9.UTANG_GAJI', 'L1.9.UTANG_BPJS', 'L1.9.UTANG_THR', 'L1.9.UTANG_BONUS', 'L1.9.LIAB_IMBALAN', 'L1.13.SALDO_PPN',
        'L1.13.UTANG_PPH', 'L1.13.PAJAK_TANGGUHAN_SALDO', 'L1.13.MODAL']
SA_UBAH = {('L1.14.UTANG_BAHAN', ''): 650000000, ('L1.13.SALDO_PPN', ''): 2000000, ('L1.9.UTANG_GAJI', 'k=LANGSUNG'): 9000000,
           ('L1.9.UTANG_THR', 'k=LANGSUNG'): 36000000, ('L1.9.UTANG_BPJS', 'k=LANGSUNG'): 1500000, ('L1.13.MODAL', ''): 3500000000}
for (i, x), v in SA0.items():
    if i in L1SA: sa(i, x, SA_UBAH.get((i, x), v))
for c in C: sa('L1.14.UM_PELANGGAN', ix(c=c), 5000000 if c == CR else 0)
sav = lambda i: sum(F(v) for j, _, v in SA if j == i)
TB0 = [('KAS', sav('L1.15.KAS')), ('PIUTANG', sav('L1.14.PIUTANG')), ('CKPN', -sav('L1.14.CKPN_SALDO')), ('UM_BELI', sav('L1.14.UM_PEMASOK')),
       ('PREPAID', sav('L1.12.PREPAID_SALDO')), ('PERS_BAHAN', pb), ('PERS_PANEN', ph), ('ASET_BIO_BIAYA', bio), ('ASET_BIO_NW', nw),
       ('ASET_TETAP', sav('L1.11.HARGA')), ('AKUM', -sav('L1.11.AKUM')), ('ASET_PAJAK_TANGGUHAN', sav('L1.13.PAJAK_TANGGUHAN_SALDO')),
       ('UTANG_USAHA', -sav('L1.14.UTANG_BAHAN')), ('UTANG_LAIN', -sav('L1.14.UTANG_LAIN')), ('UM_JUAL', -sav('L1.14.UM_PELANGGAN')),
       ('AKRUAL', -sav('L1.12.AKRUAL')), ('UTANG_THR', -sav('L1.9.UTANG_THR')), ('UTANG_GAJI', -sav('L1.9.UTANG_GAJI')), ('UTANG_BPJS', -sav('L1.9.UTANG_BPJS')),
       ('LIAB_IMBALAN', -sav('L1.9.LIAB_IMBALAN')), ('UTANG_PPN', -sav('L1.13.SALDO_PPN')), ('UTANG_BANK', -sav('L1.12.PINJAMAN')),
       ('PROVISI', -sav('L1.12.PROVISI')), ('UTANG_PLASMA', -UTANG_PLASMA0), ('MODAL', -sav('L1.13.MODAL'))]
laba = sum(F(v) for _, v in TB0)                     # saldo laba ditahan = penyeimbang neraca pembuka
assert laba > 0, laba
TB0.append(('SALDO_LABA', -laba))
sa('L1.13.SALDO_LABA', '', laba); sa('L1.13.AKUM_OCI', '', 0)
TB0 = [(a, v) for a, v in TB0 if v]
W(MAS + '/saldo_awal.csv', ['id', 'indeks', 'nilai'], SA)
W(MAS + '/tb_awal.csv', ['akun', 'nilai'], [[a, num(v)] for a, v in TB0])

# ------------------------------------------------------------------ pemeriksaan berkas
assert sum(F(v) for _, v in TB0) == 0
rd = lambda f: list(csv.DictReader(open(OUT + '/' + f, encoding='utf-8')))
ps = {r['id']: r for r in rd('POS-SALDO.csv')}
di = {r['id']: r for r in rd('DAFTAR-INPUT.csv')}
for i, x, per, v in IS:
    assert i in di, i
    dims = [d for d in di[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
    assert di[i]['tipe'] == 'ASUMSI' or i.startswith('L1.11.'), (i, di[i]['tipe'])   # register aset tetap pembuka (K-06)
for i, x, v in SA:
    assert i in ps, i
    dims = [d for d in ps[i]['dimensi'].split(',') if d and d != '-']
    assert ([kv.split('=')[0] for kv in x.split('|')] if x else []) == dims, (i, x, dims)
angset = {(a[0], a[2]) for a in ang}
for row in IS + [[r[0], r[1]] for r in SA]:
    for kv in filter(None, row[1].split('|')):
        d, v = kv.split('=', 1); assert (d, v) in angset, (row[0], kv)
for i, x, per, v in IS:                               # nilai teks penempatan kandang harus anggota s
    if i == K3 + 'KANDANG_FLOK': assert ('s', v) in angset, v
akun_ok = {r['kunci'] for r in rd('AKUN-TB.csv')}
for a, _ in TB0: assert a in akun_ok, a
# lapis paling khusus: tidak ada sel engine yang diisi padahal punya pengisi di lapis 3
reg = list(csv.DictReader(open(OUT + '/paket/registry-L3-PRD-06.csv', encoding='utf-8')))
isi_engine = {(i, x) for i, x, _, _ in IS if i.startswith(E)}
for r in reg:
    for tuj in filter(None, [r['masuk_ke']]):
        mm = re.match(r'(L2\.E4\.\w+)(?:\[(.*)\])?', tuj); tid, sel = mm.group(1), mm.group(2) or ''
        tetap = dict(kv.split('=', 1) for kv in sel.split(',') if '=' in kv)
        for i, x in isi_engine:
            if i != tid: continue
            dx = dict(kv.split('=', 1) for kv in x.split('|') if kv)
            assert not all(dx.get(k) == v for k, v in tetap.items()), ('isi di lapis 3', i, x, r['id'])
# porsi kanal dan bauran per baris berjumlah 1
for p in P: assert abs(sum(v for (q, c), v in PORSI_KANAL.items() if q == p) - 1) < 1e-12, p
for h, d in list(BAURAN_GRADE.items()) + list(BAURAN_PANEN.items()): assert abs(sum(d.values()) - 1) < 1e-12, h
print('isian', len(IS), '| saldo_awal', len(SA), '| tb_awal', len(TB0), 'jumlah', sum(F(v) for _, v in TB0), '| saldo laba pembuka', num(laba))
