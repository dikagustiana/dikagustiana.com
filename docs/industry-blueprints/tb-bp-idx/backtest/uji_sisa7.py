"""Uji paket kerja ketujuh "sisa registry Fase 7" (BP-SKEMA §17, kerja/SISA-REGISTRY-7.md).
Masukan back test disalin ke folder sementara (masukan asli tidak diubah). Angka harapan ditulis di bawah SEBELUM mesin dijalankan,
dihitung tangan dari angka KUNCI.md paket itu dan isian skenario uji. Tidak ada rumus registry yang disalin.

Butir A: kebutuhan operator HC_STASIUN ikut shift tambahan yang dibuka (E2 pada PRD-03, E3 pada PRD-01).
  PRD-03 (KUNCI: karyawan LANGSUNG 6 orang; lini oven 1; jam per shift 8; hari kerja 25/23/26; jam mesin oven melebihi 1 shift dasar
  tiap bulan, jadi dengan 1 shift cadangan oven membuka 1 shift tiap bulan, lihat uji_sisa.py J1)
    H0  oven 1 shift dasar, 4 orang per lini, tanpa cadangan       -> HC oven 4, kebutuhan 4, cek operator 0
    H1  seperti H0 + 1 shift cadangan                               -> HC oven 4 x (1 + 1) = 8, kebutuhan 8, cek operator 6 - 8 = -2
    H2  seperti H1 + 3 pekerja harian E2                            -> cek operator 6 + 3 - 8 = 1 -> 0
  PRD-01 (KUNCI: LANGSUNG 8 orang; lini persiapan 1, proses 1, pengeringan 2, kemas 1; shift dasar 2, 2, 1, 1; proses utama membuka
  1 shift di Februari, pengeringan tidak pernah)
    H3  orang per lini persiapan 1, proses 1, pengeringan 1, kemas 2 -> HC 2, 2(+1 Feb), 2, 2; kebutuhan 8 / 9 / 8; cek 0 / -1 / 0
Butir B: pemakaian kemasan lain per unit keluar (lapis khusus PRD-21 dan PRD-23 ke L2.E2.RESEP, PRD-14 ke L2.E3.RESEP_KELUAR) untuk
  anggota bahan bertanda KEMASAN_LAIN. Masukan salinan diberi anggota bahan baru; isian pengganjal kemasan produk itu dikosongkan.
  Volume produksi barang bagus per produk (tidak bergantung pada blok ini) diambil dari keluaran garis dasar dan ditulis sebagai angka.
    K21 PRD-21: kain jadi dikemas pembungkus gulungan (1 per 80 meter, harga PO 6.000); isian pcs per karton kain jadi dikosongkan
    K23 PRD-23: panel 1 peti per unit, lampu 1 karton per 50 unit (harga PO 250.000); panjang drum panel dan lampu dikosongkan;
        bahan lain tanpa penanda (label dan segel, resep isian engine 2 per panel) tetap memakai isian engine
    K14 PRD-14: semen curah 1 segel per 30 ton, bata ringan 1 bungkus palet per 2 m3 (harga 15.000); isi sak curah dan bata dikosongkan
    N21 pemakaian diisi tanpa bahan bertanda             -> semua sel sama persis dengan tanpa isian (kecuali sel isian itu)
    N21b bahan karton yang sudah punya pengisi tetap ditandai -> resep karton tetap dari pengisi anggota tetap (paling khusus menang)
Butir C: L2.E8.TERSERAP_PCT dijaga (OPS-54, KUNCI.md: SDM LANGSUNG tanpa upah harian 676.907.520; porsi biaya bersama 1).
    C54 jam per shift dan jam lembur semua peran dikosongkan -> jam kapasitas nol -> porsi terserap 0, upah terserap 0,
        beban tenaga menganggur = seluruh SDM LANGSUNG (uang tidak hilang); tanpa penjaga: GALAT.
Butir D: OPS-33 (cover 11.200 Januari tanpa skenario; porsi per cover makanan 0,9, minuman 1,1, camilan 0,4).
    D0 tanpa skenario: porsi dine-in Januari 10.080 / 12.320 / 4.480 (sama dengan sebelum perbaikan).
    D5 skenario volume +10%: porsi dine-in sesudah skenario = cover sesudah skenario x porsi per cover (Januari 11.088 / 13.552 / 4.928),
       bukan dikali skenario dua kali (12.196,8). Bulan lain: relasi yang sama terhadap cover mesin.
    Memo biaya resep per porsi naik sebesar bahan beli langsung (gramasi x harga beli): makanan kemasan 0,5 x 1.500 = 750;
       minuman susu 0,12 x 22.000 (Maret 23.000) + kemasan 0,4 x 1.500 = 3.240 / 3.240 / 3.360; camilan 0,03 x susu + 0,5 x 1.500 =
       1.410 / 1.410 / 1.440. Food cost teoretis naik sebesar volume jual x kenaikan itu.
Pakai: python3 -I uji_sisa7.py [--mutasi]"""
import csv, os, shutil, subprocess, sys, tempfile
MESIN = '/home/claude/mesin/hitung.py'
PAKET = {'PRD-03': '/home/claude/kerja/paket/PRD-03', 'PRD-01': '/home/claude/kerja/paket/PRD-01'}
BLN = ['2027-01', '2027-02', '2027-03']
GAGAL = []
BUTIR = os.environ.get('SISA7_BUTIR', 'ABCD')   # butir yang diuji (semua bila tidak diisi)

# ---------------- harapan hitung tangan: butir A ----------------
HK3 = [25, 23, 26]
HC_LANGSUNG3 = 6
ORANG_OVEN = 4
HC_OVEN_H0 = [ORANG_OVEN * 1 * 1] * 3                       # 4
HC_OVEN_H1 = [ORANG_OVEN * 1 * (1 + 1)] * 3                 # 8
CEK_HC_H0 = [min(0, HC_LANGSUNG3 - 4)] * 3                  # 0
CEK_HC_H1 = [min(0, HC_LANGSUNG3 - 8)] * 3                  # -2
CEK_HC_H2 = [min(0, HC_LANGSUNG3 + 3 - 8)] * 3              # 0
JO_TERSEDIA_OVEN = [ORANG_OVEN * 1 * 1 * 8 * h for h in HK3]        # 800 / 736 / 832 (shift dasar saja)
JO_EFEKTIF_OVEN = [ORANG_OVEN * 1 * (1 + 1) * 8 * h for h in HK3]   # 1.600 / 1.472 / 1.664
HK1 = [25, 23, 26]
HC_LANGSUNG1 = 8
HC_E3 = {'persiapan bahan': [1 * 1 * 2] * 3, 'proses utama': [1 * 1 * (2 + n) for n in (0, 1, 0)],
         'pengeringan': [1 * 2 * 1] * 3, 'kemas': [2 * 1 * 1] * 3}
BUTUH_H3 = [8, 9, 8]
CEK_HC_H3 = [0, -1, 0]
JO_TERSEDIA_PROSES = [1 * 1 * 2 * 8 * h for h in HK1]               # 400 / 368 / 416
JO_EFEKTIF_PROSES = [1 * 1 * (2 + n) * 8 * h for h, n in zip(HK1, (0, 1, 0))]   # 400 / 552 / 416


# ---------------- harapan hitung tangan: butir B ----------------
VOL_KAIN = [56161.29032258064516129032258, 62195.85253456221198156682028, 62578.34101382488479262672811]   # PRD-21 kain jadi
VOL_PANEL = [22.90322580645161290322580645, 20.45391705069124423963133641, 29.48156682027649769585253456]   # PRD-23
VOL_LAMPU = [8661.29032258064516129032258, 11410.13824884792626728110599, 11170.5069124423963133640553]
VOL_CURAH = [5248.887096774193548387096774, 3937.675576036866359447004609, 6334.326267281105990783410138]  # PRD-14 (ton)
VOL_BATA = [4564.864516129032258064516129, 4861.25345622119815668202765, 5994.571428571428571428571429]    # PRD-14 (m3)
# PRD-21: pembungkus 1/80 per meter, selisih pakai kosong, harga PO 6.000 tanpa potongan, ongkos, susut, kurs, skenario
PAKAI_BUNGKUS = [v / 80 for v in VOL_KAIN]                     # 702,02 / 777,45 / 782,23 lembar
BIAYA_BUNGKUS = [v * 6000 for v in PAKAI_BUNGKUS]              # 4.212.097 / 4.664.689 / 4.693.376
TURUN_KARTON = [v / 80 * 1.01 for v in VOL_KAIN]               # karton kain jadi dulu 1/80 per meter, selisih pakai karton 1%
# PRD-23: peti panel 1 per unit, karton lampu 0,02 per unit; drum dulu 1/1 dan 1/50 per unit, selisih pakai drum kosong
PAKAI_PETI_PANEL = [v * 1 for v in VOL_PANEL]
PAKAI_PETI_LAMPU = [v * 0.02 for v in VOL_LAMPU]
PAKAI_PETI = [a + b for a, b in zip(PAKAI_PETI_PANEL, PAKAI_PETI_LAMPU)]  # 196,13 / 248,66 / 252,89
BIAYA_PETI = [v * 250000 for v in PAKAI_PETI]
PAKAI_LABEL_PANEL = [v * 2 for v in VOL_PANEL]                  # bahan lain tanpa penanda: resep isian engine 2 per panel, basis bagus
TURUN_DRUM = [a / 1 + b / 50 for a, b in zip(VOL_PANEL, VOL_LAMPU)]
# PRD-14: segel curah 1/30 per ton, bungkus palet bata 0,5 per m3; kantong dulu 1/30 (pecah 0) dan 1/2 x 1,02 (pecah 2%)
PAKAI_SEGEL_CURAH = [v / 30 for v in VOL_CURAH]
PAKAI_SEGEL_BATA = [v * 0.5 for v in VOL_BATA]
PAKAI_SEGEL = [a + b for a, b in zip(PAKAI_SEGEL_CURAH, PAKAI_SEGEL_BATA)]
BIAYA_SEGEL_CURAH = [v * 15000 for v in PAKAI_SEGEL_CURAH]
BIAYA_SEGEL_BATA = [v * 15000 for v in PAKAI_SEGEL_BATA]
TURUN_KANTONG = [a / 30 * 1 + b / 2 * 1.02 for a, b in zip(VOL_CURAH, VOL_BATA)]


# ---------------- harapan hitung tangan: butir C ----------------
# KUNCI.md OPS-54 (tabel SDM): biaya SDM LANGSUNG 695.224.320 / 693.697.920 / 695.224.320 memuat upah harian (K-52) jam harian x 45.000 x 1,06
# = 18.316.800 / 16.790.400 / 18.316.800. Dengan jam per shift kosong jam pekerja harian nol, jadi upah harian nol (koreksi harapan
# 20 Des: versi pertama lupa bahwa upah harian ikut jam shift).
SDM_LANGSUNG54 = [695224320.00 - 18316800.00, 693697920.00 - 16790400.00, 695224320.00 - 18316800.00]   # 676.907.520 tiap bulan


# ---------------- harapan hitung tangan: butir D ----------------
PORSI_COVER = {'menu makanan utama': 0.9, 'menu minuman': 1.1, 'camilan dan dessert': 0.4}
COVER_JAN = 11200
DINE_D0_JAN = {p: COVER_JAN * x for p, x in PORSI_COVER.items()}               # 10.080 / 12.320 / 4.480
DINE_D5_JAN = {p: COVER_JAN * 1.1 * x for p, x in PORSI_COVER.items()}         # 11.088 / 13.552 / 4.928
RESEP_LAMA33 = {'menu makanan utama': [15118.22286057483237883405202, 15284.93027383829409079328076, 15503.73640989509725539298674],
                'menu minuman': [630.805358023578168020173172, 637.2682178430797366352346358, 639.0155358510701393334114316],
                'camilan dan dessert': [2790.998630605624056955488094, 2900.749236310127103058000418, 2828.202015030685535076421502]}  # garis dasar
SUSU = [22000, 22000, 23000]; KEMAS = 1500
TAMBAH_RESEP33 = {'menu makanan utama': [0.5 * KEMAS] * 3,
                  'menu minuman': [0.12 * h + 0.4 * KEMAS for h in SUSU],
                  'camilan dan dessert': [0.03 * h + 0.5 * KEMAS for h in SUSU]}
VOL_JUAL33 = {'menu makanan utama': [17460, 15457.5, 19185], 'menu minuman': [17240, 15242.5, 18965], 'camilan dan dessert': [6400, 5660, 7040]}
FOOD_LAMA33 = [292701646.7538390549156254576, 262398611.1958438931974079836, 329468654.8470690122041106058]   # garis dasar
FOOD_BARU33 = [FOOD_LAMA33[t] + sum(VOL_JUAL33[p][t] * TAMBAH_RESEP33[p][t] for p in PORSI_COVER) for t in range(3)]


# ---------------- alat ----------------
def jalan(kode, paket, tambah, ubah_masukan=None):
    d = tempfile.mkdtemp(prefix='sisa7_'); m = os.path.join(d, 'm'); shutil.copytree(f'/home/claude/backtest/{kode}/masukan', m)
    if ubah_masukan: ubah_masukan(m)
    with open(m + '/isian.csv', 'a', encoding='utf-8') as h:
        for i, x, v in tambah: h.write(f'{i},{x},*,{v}\n')
    r = subprocess.run(['python3', '-I', MESIN, paket, m, d + '/k'], capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr[-800:])
    H = {}
    for q in csv.DictReader(open(d + '/k/hasil.csv', encoding='utf-8')):
        H.setdefault((q['id'], q['indeks']), {})[q['periode']] = q['nilai']
    shutil.rmtree(d)
    return H


def f(H, i, x=''):
    if (i, x) not in H: raise KeyError(f'{i}[{x}] tidak ada di keluaran mesin')
    v = [H[(i, x)][b] for b in BLN]
    if 'GALAT' in v: raise ValueError(f'{i}[{x}] GALAT')
    return [float(z or 0) for z in v]


def cek(nama, dapat, harap, tol=1e-6):
    ok = len(dapat) == len(harap) and all(abs(a - b) <= tol * max(1, abs(b)) for a, b in zip(dapat, harap))
    if not ok: GAGAL.append(nama)
    print(('LULUS ' if ok else 'GAGAL ') + nama + ('' if ok else f'\n      dapat {dapat}\n      harap {harap}'))


# ---------------- butir A ----------------
def uji_a(p3, p1):
    E = 'L2.E2.'; s = 's=oven'
    dasar = [(E + 'SHIFT', s, 1), (E + 'ORANG_PER_LINI', s, ORANG_OVEN)]
    cad = [(E + 'SHIFT_CADANGAN', s, 1), (E + 'BIAYA_SHIFT_DASAR', s, 30000000)]
    H0 = jalan('PRD-03', p3, dasar)
    H1 = jalan('PRD-03', p3, dasar + cad)
    H2 = jalan('PRD-03', p3, dasar + cad + [(E + 'HC_HARIAN', '', 3)])
    cek('A E2 H0 tanpa shift tambahan', f(H0, E + 'SHIFT_AKTIF', s), [0, 0, 0])
    cek('A E2 H0 kebutuhan operator oven shift dasar', f(H0, E + 'HC_STASIUN', s), HC_OVEN_H0)
    cek('A E2 H0 ekspor kebutuhan operator', f(H0, E + 'IF_HC_BUTUH'), HC_OVEN_H0)
    cek('A E2 H0 cek operator', f(H0, 'L1.9.CEK_HC'), CEK_HC_H0)
    cek('A E2 H0 jam orang tersedia', f(H0, E + 'JAM_ORANG_TERSEDIA', s), JO_TERSEDIA_OVEN)
    cek('A E2 H1 shift tambahan oven dibuka', f(H1, E + 'SHIFT_AKTIF', s), [1, 1, 1])
    cek('A E2 H1 kebutuhan operator oven termasuk shift tambahan', f(H1, E + 'HC_STASIUN', s), HC_OVEN_H1)
    for st in ('campur', 'kemas'):
        cek(f'A E2 H1 kebutuhan operator {st} (orang per lini kosong)', f(H1, E + 'HC_STASIUN', 's=' + st), [0, 0, 0])
    cek('A E2 H1 ekspor kebutuhan operator', f(H1, E + 'IF_HC_BUTUH'), HC_OVEN_H1)
    cek('A E2 H1 kebutuhan operator lapis umum', f(H1, 'L2.IF.HC_BUTUH'), HC_OVEN_H1)
    cek('A E2 H1 cek operator negatif', f(H1, 'L1.9.CEK_HC'), CEK_HC_H1)
    cek('A E2 H1 jam orang tersedia tetap shift dasar', f(H1, E + 'JAM_ORANG_TERSEDIA', s), JO_TERSEDIA_OVEN)
    cek('A E2 H1 jam orang efektif', f(H1, E + 'JAM_ORANG_EFEKTIF', s), JO_EFEKTIF_OVEN)
    cek('A E2 H2 pekerja harian menutup kekurangan', f(H2, 'L1.9.CEK_HC'), CEK_HC_H2)
    E = 'L2.E3.'
    H3 = jalan('PRD-01', p1, [(E + 'ORANG_PER_LINI', 's=persiapan bahan', 1), (E + 'ORANG_PER_LINI', 's=proses utama', 1),
                              (E + 'ORANG_PER_LINI', 's=pengeringan', 1), (E + 'ORANG_PER_LINI', 's=kemas', 2)])
    cek('A E3 H3 shift tambahan proses utama (KUNCI)', f(H3, E + 'SHIFT_AKTIF', 's=proses utama'), [0, 1, 0])
    for st, v in HC_E3.items():
        cek(f'A E3 H3 kebutuhan operator {st}', f(H3, E + 'HC_STASIUN', 's=' + st), v)
    cek('A E3 H3 ekspor kebutuhan operator', f(H3, E + 'IF_HC_BUTUH'), BUTUH_H3)
    cek('A E3 H3 cek operator', f(H3, 'L1.9.CEK_HC'), CEK_HC_H3)
    cek('A E3 H3 jam orang tersedia proses utama tetap shift dasar', f(H3, E + 'JAM_ORANG_TERSEDIA', 's=proses utama'), JO_TERSEDIA_PROSES)
    cek('A E3 H3 jam orang efektif proses utama', f(H3, E + 'JAM_ORANG_EFEKTIF', 's=proses utama'), JO_EFEKTIF_PROSES)


# ---------------- butir B ----------------
def ubah(anggota, buang):
    """Fungsi pengubah salinan masukan: tambah baris anggota.csv, buang baris isian.csv yang diawali salah satu teks di buang."""
    def f(m):
        if anggota:
            with open(m + '/anggota.csv', 'a', encoding='utf-8') as h:
                for a in anggota: h.write(a + '\n')
        if buang:
            rows = open(m + '/isian.csv', encoding='utf-8').read().splitlines(True)
            sisa = [r for r in rows if not any(r.startswith(b) for b in buang)]
            assert len(rows) - len(sisa) == len(buang), 'isian yang akan dibuang tidak ditemukan'
            open(m + '/isian.csv', 'w', encoding='utf-8').write(''.join(sisa))
    return f


def selisih(a, b): return [x - y for x, y in zip(a, b)]


def uji_b(pk):
    E = 'L2.E2.'; K = 'L3.PRD21.'; mb = 'm=pembungkus gulungan'
    B21 = jalan('PRD-21', pk['PRD-21'], [])
    K21 = jalan('PRD-21', pk['PRD-21'], [(K + 'KELOMPOK_KEMASAN', mb, 'KEMASAN_LAIN'), (K + 'KEMASAN_LAIN_UNIT', 'p=kain jadi|' + mb, 0.0125),
                                         (K + 'HARGA_PO', mb, 6000)],
                ubah(['m,E2,pembungkus gulungan,'], ['L3.PRD21.PCS_PER_KARTON,p=kain jadi,']))
    cek('B K21 basis pakai kemasan lain = barang bagus', [1.0 if v == 'BAGUS' else 0.0 for v in (K21[(E + 'BASIS_PAKAI', mb)][b] for b in BLN)], [1, 1, 1])
    cek('B K21 resep kain jadi pembungkus', f(K21, E + 'RESEP', 'p=kain jadi|' + mb), [0.0125] * 3)
    cek('B K21 resep garmen atasan pembungkus kosong', f(K21, E + 'RESEP', 'p=garmen FOB atasan|' + mb), [0, 0, 0])
    cek('B K21 resep kain jadi karton kini nol', f(K21, E + 'RESEP', 'p=kain jadi|m=karton dan kemasan'), [0, 0, 0])
    cek('B K21 resep garmen atasan karton tetap 1/60', f(K21, E + 'RESEP', 'p=garmen FOB atasan|m=karton dan kemasan'), [1 / 60] * 3)
    cek('B K21 pemakaian standar pembungkus', f(K21, E + 'PAKAI_STD', 'p=kain jadi|' + mb), PAKAI_BUNGKUS, 1e-9)
    cek('B K21 pemakaian pembungkus per bahan', f(K21, E + 'PAKAI_M', mb), PAKAI_BUNGKUS, 1e-9)
    cek('B K21 harga pembungkus', f(K21, E + 'HARGA_BAHAN', mb), [6000] * 3)
    cek('B K21 biaya bahan kain jadi pembungkus', f(K21, E + 'BIAYA_BAHAN', 'p=kain jadi|' + mb), BIAYA_BUNGKUS, 1e-9)
    cek('B K21 pemakaian karton turun sebesar karton kain jadi', selisih(f(B21, E + 'PAKAI_M', 'm=karton dan kemasan'), f(K21, E + 'PAKAI_M', 'm=karton dan kemasan')), TURUN_KARTON, 1e-9)
    cek('B K21 volume kain jadi tidak berubah', f(K21, E + 'VOL_PROD', 'p=kain jadi'), VOL_KAIN, 1e-12)
    # netral
    N21 = jalan('PRD-21', pk['PRD-21'], [(K + 'KEMASAN_LAIN_UNIT', 'p=kain jadi|m=karton dan kemasan', 0.5)])
    beda = [k for k in B21 if k[0] != K + 'KEMASAN_LAIN_UNIT' and N21.get(k) != B21[k]]
    cek('B N21 pemakaian diisi tanpa bahan bertanda: semua sel sama', [len(beda)], [0])
    if beda: print('     ', beda[:5])
    N21b = jalan('PRD-21', pk['PRD-21'], [(K + 'KELOMPOK_KEMASAN', 'm=karton dan kemasan', 'KEMASAN_LAIN'),
                                          (K + 'KEMASAN_LAIN_UNIT', 'p=kain jadi|m=karton dan kemasan', 0.5)])
    beda = [k for k in B21 if k[0] not in (K + 'KEMASAN_LAIN_UNIT', K + 'KELOMPOK_KEMASAN', K + 'KEMASAN_LAIN_RESEP') and N21b.get(k) != B21[k]]
    cek('B N21b karton bertanda tetap memakai pengisi anggota tetap: semua sel sama', [len(beda)], [0])
    if beda: print('     ', beda[:5])
    K = 'L3.PRD23.'; mp = 'm=peti dan karton'; ml = 'm=label dan segel'
    B23 = jalan('PRD-23', pk['PRD-23'], [])
    K23 = jalan('PRD-23', pk['PRD-23'], [(K + 'KELOMPOK_KEMASAN', mp, 'KEMASAN_LAIN'), (K + 'KEMASAN_LAIN_UNIT', 'p=panel listrik|' + mp, 1),
                                         (K + 'KEMASAN_LAIN_UNIT', 'p=lampu dan perlengkapan|' + mp, 0.02), (K + 'HARGA_PO', mp, 250000),
                                         (E + 'RESEP', 'p=panel listrik|' + ml, 2), (E + 'BASIS_PAKAI', ml, 'BAGUS'), (K + 'HARGA_PO', ml, 1000)],
                ubah(['m,E2,peti dan karton,', 'm,E2,label dan segel,'], ['L3.PRD23.PANJANG_DRUM,p=panel listrik,', 'L3.PRD23.PANJANG_DRUM,p=lampu dan perlengkapan,']))
    cek('B K23 bahan lain tanpa penanda tetap dari isian engine', f(K23, E + 'RESEP', 'p=panel listrik|' + ml), [2, 2, 2])
    cek('B K23 pemakaian bahan lain tanpa penanda', f(K23, E + 'PAKAI_STD', 'p=panel listrik|' + ml), PAKAI_LABEL_PANEL, 1e-9)
    cek('B K23 resep panel peti', f(K23, E + 'RESEP', 'p=panel listrik|' + mp), [1, 1, 1])
    cek('B K23 resep panel drum kini nol', f(K23, E + 'RESEP', 'p=panel listrik|m=kemasan dan drum'), [0, 0, 0])
    cek('B K23 resep kabel daya drum tetap 1/500', f(K23, E + 'RESEP', 'p=kabel daya|m=kemasan dan drum'), [1 / 500] * 3)
    cek('B K23 pemakaian peti panel', f(K23, E + 'PAKAI_STD', 'p=panel listrik|' + mp), PAKAI_PETI_PANEL, 1e-9)
    cek('B K23 pemakaian peti lampu', f(K23, E + 'PAKAI_STD', 'p=lampu dan perlengkapan|' + mp), PAKAI_PETI_LAMPU, 1e-9)
    cek('B K23 pemakaian peti per bahan', f(K23, E + 'PAKAI_M', mp), PAKAI_PETI, 1e-9)
    cek('B K23 nilai pembelian peti (tanpa stok awal dan stok target)', f(K23, E + 'BELI_RP', mp), BIAYA_PETI, 1e-9)
    cek('B K23 pemakaian drum turun sebesar drum panel dan lampu', selisih(f(B23, E + 'PAKAI_M', 'm=kemasan dan drum'), f(K23, E + 'PAKAI_M', 'm=kemasan dan drum')), TURUN_DRUM, 1e-9)
    E = 'L2.E3.'; K = 'L3.PRD14.'; ms = 'm=segel dan bungkus palet'
    B14 = jalan('PRD-14', pk['PRD-14'], [])
    K14 = jalan('PRD-14', pk['PRD-14'], [(K + 'KELOMPOK_KEMASAN', ms, 'KEMASAN_LAIN'), (K + 'KEMASAN_LAIN_UNIT', 'p=semen curah|' + ms, 1 / 30),
                                         (K + 'KEMASAN_LAIN_UNIT', 'p=bata ringan AAC|' + ms, 0.5), (E + 'HARGA_LOKAL', ms, 15000)],
                ubah(['m,E3,segel dan bungkus palet,'], ['L3.PRD14.ISI_SAK,p=semen curah,', 'L3.PRD14.ISI_SAK,p=bata ringan AAC,']))
    cek('B K14 resep keluar curah segel', f(K14, E + 'RESEP_KELUAR', 'p=semen curah|' + ms), [1 / 30] * 3)
    cek('B K14 resep keluar semen kantong segel kosong', f(K14, E + 'RESEP_KELUAR', 'p=semen kantong|' + ms), [0, 0, 0])
    cek('B K14 resep keluar curah kantong kini nol', f(K14, E + 'RESEP_KELUAR', 'p=semen curah|m=kantong dan kemasan'), [0, 0, 0])
    cek('B K14 pemakaian segel curah per unit keluar', f(K14, E + 'PAKAI_STD', 'p=semen curah|' + ms), PAKAI_SEGEL_CURAH, 1e-9)
    cek('B K14 pemakaian bungkus palet bata', f(K14, E + 'PAKAI_STD', 'p=bata ringan AAC|' + ms), PAKAI_SEGEL_BATA, 1e-9)
    cek('B K14 harga segel', f(K14, E + 'HARGA_BAHAN', ms), [15000] * 3)
    cek('B K14 biaya bahan curah segel', f(K14, E + 'BIAYA_BAHAN', 'p=semen curah|' + ms), BIAYA_SEGEL_CURAH, 1e-9)
    cek('B K14 biaya bahan bata bungkus palet', f(K14, E + 'BIAYA_BAHAN', 'p=bata ringan AAC|' + ms), BIAYA_SEGEL_BATA, 1e-9)
    cek('B K14 pemakaian kantong turun sebesar kantong curah dan bata', selisih(f(B14, E + 'PAKAI_M', 'm=kantong dan kemasan'), f(K14, E + 'PAKAI_M', 'm=kantong dan kemasan')), TURUN_KANTONG, 1e-9)
    cek('B K14 volume curah tidak berubah', f(K14, E + 'VOL_PROD', 'p=semen curah'), VOL_CURAH, 1e-12)


def uji_c(pk):
    E = 'L2.E8.'
    C54 = jalan('OPS-54', pk['OPS-54'], [], ubah([], ['L2.E8.JAM_SHIFT,r=inspektur lapangan,', 'L2.E8.JAM_SHIFT,r=penyusun laporan dan reviewer,',
                                                     'L2.E8.JAM_LEMBUR,r=inspektur lapangan,', 'L2.E8.JAM_LEMBUR,r=penyusun laporan dan reviewer,']))
    cek('C C54 porsi terserap tanpa jam kapasitas', f(C54, E + 'TERSERAP_PCT'), [0, 0, 0])
    cek('C C54 upah terserap nol', f(C54, E + 'TERSERAP_UPAH'), [0, 0, 0])
    cek('C C54 seluruh SDM langsung menjadi beban tenaga menganggur', f(C54, E + 'BENCH'), SDM_LANGSUNG54, 1e-12)
    cek('C C54 SDM langsung (KUNCI tanpa upah harian)', f(C54, 'L1.9.BIAYA_SDM', 'k=LANGSUNG'), SDM_LANGSUNG54, 1e-12)
    cek('C C54 neraca tidak galat', [abs(x) < 1e-6 for x in f(C54, 'L1.15.CEK_NERACA')], [True] * 3)


def uji_d(pk):
    E = 'L2.E2.'; K = 'L3.OPS33.'
    D0 = jalan('OPS-33', pk['OPS-33'], [])
    D5 = jalan('OPS-33', pk['OPS-33'], [('L1.17.SKEN_VOL', '', 0.1)])
    for p in PORSI_COVER:
        x = f'p={p}|c=dine-in'
        cek(f'D D0 porsi dine-in {p} Januari tanpa skenario', f(D0, E + 'VOL_JUAL_BP', x)[:1], [DINE_D0_JAN[p]])
        cek(f'D D5 porsi dine-in {p} Januari skenario volume sekali', f(D5, E + 'VOL_JUAL_BP', x)[:1], [DINE_D5_JAN[p]], 1e-12)
        cover = [sum(v) for v in zip(*[f(D5, 'L2.E5.TERJUAL', k[1]) for k in D5 if k[0] == 'L2.E5.TERJUAL'])]
        cek(f'D D5 porsi dine-in {p} = cover sesudah skenario x porsi per cover', f(D5, E + 'VOL_JUAL_BP', x), [c * PORSI_COVER[p] for c in cover], 1e-12)
        cek(f'D D0 biaya resep per porsi {p} termasuk bahan beli langsung', [a - b for a, b in zip(f(D0, K + 'BIAYA_RESEP_PORSI', 'p=' + p), RESEP_LAMA33[p])],
            TAMBAH_RESEP33[p], 1e-9)
    cek('D D0 food cost teoretis', f(D0, K + 'FOOD_COST_TEORETIS'), FOOD_BARU33, 1e-12)


PAKET_B = {k: f'/home/claude/kerja/paket/{k}' for k in ('PRD-21', 'PRD-23', 'PRD-14', 'OPS-54', 'OPS-33')}


def semua(p3, p1, pk=None):
    if 'A' in BUTIR: uji_a(p3, p1)
    if 'B' in BUTIR: uji_b(pk or PAKET_B)
    if 'C' in BUTIR: uji_c(pk or PAKET_B)
    if 'D' in BUTIR: uji_d(pk or PAKET_B)


MUTASI = [  # (nama, id, kolom, teks lama, teks baru)
 ('MA1 E2 kebutuhan operator tanpa shift tambahan', 'L2.E2.HC_STASIUN', 'rumus', ' + L2.E2.SHIFT_AKTIF[s]', ''),
 ('MA2 E3 kebutuhan operator tanpa shift tambahan', 'L2.E3.HC_STASIUN', 'rumus', ' + L2.E3.SHIFT_AKTIF[s]', ''),
 ('MA3 E2 jam orang tersedia lewat kebutuhan operator (ikut shift tambahan)', 'L2.E2.JAM_ORANG_TERSEDIA', 'rumus',
  'L2.E2.ORANG_PER_LINI[s] * L2.E2.LINI[s] * L2.E2.SHIFT[s]', 'L2.E2.HC_STASIUN[s]'),
 ('MA4 E3 jam orang tersedia lewat kebutuhan operator (ikut shift tambahan)', 'L2.E3.JAM_ORANG_TERSEDIA', 'rumus',
  'L2.E3.ORANG_PER_LINI[s] * L2.E3.LINI[s] * L2.E3.SHIFT[s]', 'L2.E3.HC_STASIUN[s]'),
 ('MA5 E2 shift tambahan dikali dua di kebutuhan operator', 'L2.E2.HC_STASIUN', 'rumus', ' + L2.E2.SHIFT_AKTIF[s]', ' + L2.E2.SHIFT_AKTIF[s] + L2.E2.SHIFT_AKTIF[s]'),
 ('MB1 PRD-21 pemakaian kemasan lain tidak masuk resep', 'L3.PRD21.KEMASAN_LAIN_RESEP', 'masuk_ke', 'L2.E2.RESEP', 'L2.E2.SELISIH_PAKAI_X'),
 ('MB2 PRD-21 basis kemasan lain per unit masuk', 'L3.PRD21.BASIS_KEMASAN_LAIN', 'rumus', 'BAGUS', 'MASUK'),
 ('MB3 PRD-23 kemasan lain menimpa semua bahan (tanpa saringan)', 'L3.PRD23.KEMASAN_LAIN_RESEP', 'masuk_ke', '[p,m: L3.PRD23.KELOMPOK_KEMASAN=KEMASAN_LAIN]', '[p,m]'),
 ('MB6 PRD-21 resep kemasan lain tanpa saringan penanda', 'L3.PRD21.KEMASAN_LAIN_RESEP', 'rumus', '[p,m: L3.PRD21.KELOMPOK_KEMASAN=KEMASAN_LAIN]', '[p,m]'),
 ('MC1 E8 porsi terserap tanpa penjaga', 'L2.E8.TERSERAP_PCT', 'rumus', 'JIKA(JUMLAH_r(L2.E8.JAM_KAPASITAS[r]), JUMLAH_r(L2.E8.JAM_DIBUTUHKAN[r]) / JUMLAH_r(L2.E8.JAM_KAPASITAS[r]), L1.0.NOL)', 'JUMLAH_r(L2.E8.JAM_DIBUTUHKAN[r]) / JUMLAH_r(L2.E8.JAM_KAPASITAS[r])'),
 ('MC2 E8 tanpa jam kapasitas dianggap terserap penuh', 'L2.E8.TERSERAP_PCT', 'rumus', 'L1.0.NOL))', 'L1.0.SATU))'),
 ('MD1 OPS-33 porsi dine-in dikali skenario dua kali', 'L3.OPS33.VOL_DINE_IN', 'rumus', ' / (L1.0.SATU + L1.17.SKEN_VOL)', ''),
 ('MD2 OPS-33 biaya resep hanya harga transfer', 'L3.OPS33.BIAYA_RESEP_PORSI', 'rumus', 'L2.E2.HARGA_BAHAN[m]', 'L3.OPS33.HARGA_TRANSFER[m] * (L1.0.SATU + L1.17.SKEN_BAHAN)'),
 ('MB4 PRD-14 kemasan lain masuk resep per unit masuk', 'L3.PRD14.KEMASAN_LAIN_RESEP', 'masuk_ke', 'L2.E3.RESEP_KELUAR', 'L2.E3.RESEP_MASUK'),
 ('MB5 PRD-23 basis kemasan lain tidak dipaksa', 'L3.PRD23.BASIS_KEMASAN_LAIN', 'masuk_ke', 'L2.E2.BASIS_PAKAI', 'L2.E2.BASIS_PAKAI_X'),
]


def salin_mutasi(paket, i, kolom, lama, baru, d):
    p = os.path.join(d, os.path.basename(paket)); shutil.copytree(paket, p); kena = False
    for b in os.listdir(p):
        if not b.startswith('registry-'): continue
        rd = csv.DictReader(open(os.path.join(p, b), encoding='utf-8')); kol = rd.fieldnames; rows = list(rd)
        for r in rows:
            if r['id'] == i and lama in r[kolom]: r[kolom] = r[kolom].replace(lama, baru, 1); kena = True
        with open(os.path.join(p, b), 'w', newline='', encoding='utf-8') as fh:
            w = csv.DictWriter(fh, kol); w.writeheader(); w.writerows(rows)
    return p, kena


def mutasi():
    global GAGAL
    hasil = []
    for nama, i, kolom, lama, baru in MUTASI:
        if nama[1] not in BUTIR: continue
        d = tempfile.mkdtemp(prefix='mutsisa7_'); pk, kena = {}, False
        for k, pth in {**PAKET, **PAKET_B}.items():
            pk[k], x = salin_mutasi(pth, i, kolom, lama, baru, d); kena = kena or x
        if not kena: hasil.append((nama, 'TIDAK TERPASANG')); shutil.rmtree(d); continue
        GAGAL = []; so = sys.stdout; sys.stdout = open(os.devnull, 'w')
        try:
            semua(pk['PRD-03'], pk['PRD-01'], pk); st = 'TERTANGKAP' if GAGAL else 'LOLOS'
        except (SystemExit, KeyError, ValueError, AssertionError) as e:
            st = 'TERTANGKAP (galat)'; GAGAL.append(repr(e)[:80])
        finally: sys.stdout = so
        hasil.append((nama, st + (f' oleh {len(GAGAL)} pemeriksaan' if GAGAL else ''))); shutil.rmtree(d)
    for n, s in hasil: print(f'{s:<34} {n}')
    print(f'MUTASI: {sum(1 for _, s in hasil if s.startswith("TERTANGKAP"))} tertangkap dari {len(hasil)}')
    sys.exit(0 if all(s.startswith('TERTANGKAP') for _, s in hasil) else 1)


if __name__ == '__main__':
    if '--mutasi' in sys.argv: mutasi()
    try: semua(PAKET['PRD-03'], PAKET['PRD-01'])
    except (KeyError, ValueError) as e: print('GAGAL', e); GAGAL.append(str(e))
    print(f'UJI SISA7: {len(GAGAL)} gagal')
    sys.exit(1 if GAGAL else 0)
