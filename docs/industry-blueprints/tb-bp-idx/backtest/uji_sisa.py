"""Uji paket kerja kelima "sisa celah" (BP-SKEMA §15): cek jam orang dengan operator shift tambahan, dan tarif borongan per produk x stasiun/tahap.
E2 pada PRD-03 dan E3 pada PRD-01, masukan back test 3 bulan disalin ke folder sementara (masukan asli tidak diubah).
Angka harapan ditulis di bawah SEBELUM mesin dijalankan, dihitung tangan dari angka KUNCI.md paket itu (unit masuk/keluar stasiun, jam orang,
hari kerja, upah harian dan borongan, biaya SDM langsung, jam orang per produk). Tidak ada rumus registry yang disalin.

Skenario E2 (PRD-03):
  J0  oven 1 shift dasar, 0,6 orang per lini, tanpa shift cadangan                -> cek jam orang = jam orang tersedia shift dasar - jam orang
  J1  seperti J0 dengan 1 shift cadangan (jam mesin oven > jam shift dasar)         -> shift dibuka tiap bulan; operatornya ikut dihitung
  T1  tarif borongan roti tawar di kemas 200 (makanan ringan kosong = tarif stasiun 150)
  T0  tarif borongan makanan ringan di kemas diisi 150 (= tarif stasiun)            -> hasil sama persis dengan tanpa isian
Skenario E3 (PRD-01):
  J3  proses utama 1 orang per lini (shift cadangan dan pembukaan shift Februari dari data back test)
  T3  tarif borongan tepung di kemas 150 (pati kosong = tarif tahap 120)
Pakai: python3 -I uji_sisa.py [--mutasi]"""
import csv, os, shutil, subprocess, sys, tempfile
MESIN = '/home/claude/mesin/hitung.py'
PAKET = {'PRD-03': '/home/claude/kerja/paket/PRD-03', 'PRD-01': '/home/claude/kerja/paket/PRD-01'}
BLN = ['2027-01', '2027-02', '2027-03']
GAGAL = []

# ---------------- harapan hitung tangan (KUNCI.md) ----------------
IDX_UPAH = 1.05
# PRD-03 (KUNCI.md bagian 3.x, 4.x, 5.x): hari kerja; unit masuk oven = unit masuk campur (reject hanya di oven dan kemas)
HK3 = [25, 23, 26]
MASUK_OVEN = {'roti tawar': [31795.18, 29957.59, 35088.65], 'makanan ringan goreng': [25097.93, 26261.73, 27863.41]}
JM_OVEN_UNIT = {'roti tawar': 0.005, 'makanan ringan goreng': 0.006}          # jam mesin per unit masuk oven
JO_OVEN_UNIT = {'roti tawar': 0.004, 'makanan ringan goreng': 0.005}          # jam orang per unit masuk oven
JAM_ORANG_OVEN = [sum(MASUK_OVEN[p][t] * JO_OVEN_UNIT[p] for p in MASUK_OVEN) for t in range(3)]   # 252,67 / 251,14 / 279,67 (KUNCI)
JAM_MESIN_OVEN = [sum(MASUK_OVEN[p][t] * JM_OVEN_UNIT[p] for p in MASUK_OVEN) for t in range(3)]  # 309,56 / 307,36 / 342,62
JAM_PER_SHIFT_OVEN = [h * 8 * 1 * (1 - 0.1) for h in HK3]                    # 180 / 165,6 / 187,2: 1 shift dasar
SHIFT_OVEN = [1, 1, 1]                                                         # kurang 129,56 / 141,76 / 155,42 jam: bulat ke atas = 1, cadangan 1
ORANG = 0.6
JO_TERSEDIA_OVEN = [ORANG * 1 * 1 * 8 * h for h in HK3]                       # orang per lini x lini x shift dasar x jam per shift x hari kerja
JO_EFEKTIF_OVEN = [ORANG * 1 * (1 + n) * 8 * h for h, n in zip(HK3, SHIFT_OVEN)]  # 240 / 220,8 / 249,6
CEK_J0 = [min(0.0, a - b) for a, b in zip(JO_TERSEDIA_OVEN, JAM_ORANG_OVEN)]  # -132,67 / -140,74 / -154,87
CEK_J1 = [min(0.0, a - b) for a, b in zip(JO_EFEKTIF_OVEN, JAM_ORANG_OVEN)]   # -12,67 / -30,34 / -30,07
# borongan kemas PRD-03: unit keluar kemas per produk (KUNCI "upah borongan x 150 x 1,05")
KELUAR_KEMAS = {'roti tawar': [29912.90, 28184.10, 33011.41], 'makanan ringan goreng': [23127.74, 24200.18, 25676.13]}
HARIAN3 = {'roti tawar': [2670794.93, 2516437.62, 2947446.92], 'makanan ringan goreng': [2635282.59, 2757481.67, 2925657.68]}
UPAH_HARIAN3 = [5306077.52, 5273919.29, 5873104.60]
SDM_LANGSUNG3 = [52473019.13, 52337484.29, 53929431.29]
UPAH_PRODUK3 = {'roti tawar': [27998105.61, 26555548.28, 28705099.36], 'makanan ringan goreng': [24474913.52, 25781936.01, 25224331.93]}
TARIF_STASIUN3, TARIF_ROTI = 150, 200
BORONG_T1 = {'roti tawar': [x * TARIF_ROTI * IDX_UPAH for x in KELUAR_KEMAS['roti tawar']],
             'makanan ringan goreng': [x * TARIF_STASIUN3 * IDX_UPAH for x in KELUAR_KEMAS['makanan ringan goreng']]}
TAMBAH_T1 = [x * (TARIF_ROTI - TARIF_STASIUN3) * IDX_UPAH for x in KELUAR_KEMAS['roti tawar']]   # 1.570.427 / 1.479.665 / 1.733.099
# PRD-01 (KUNCI.md 3.2, 4.2, 5.2 dan upah): hari kerja, jam orang proses utama, shift dibuka, kg keluar kemas, jam orang per produk
HK1 = [25, 23, 26]
JO_PROSES = [458.3592, 475.8669, 358.5474]
SHIFT_PROSES = [0, 1, 0]
JO_TERSEDIA_PROSES = [1 * 1 * 2 * 8 * h for h in HK1]                         # 400 / 368 / 416
JO_EFEKTIF_PROSES = [1 * 1 * (2 + n) * 8 * h for h, n in zip(HK1, SHIFT_PROSES)]  # 400 / 552 / 416
CEK_J3 = [min(0.0, a - b) for a, b in zip(JO_EFEKTIF_PROSES, JO_PROSES)]     # -58,36 / 0 / 0
KELUAR_KEMAS1 = {'pati': [52745.1613, 53981.2903, 41088.8710], 'tepung': [41378.0645, 43779.9539, 32547.5806]}
UPAH_VAR1 = [17032569.45 + 11859526.45, 17689785.18 + 12317916.77, 13325030.50 + 9278192.90]   # harian + borongan, tanpa shift
SDM_LANGSUNG1 = [80642815.90, 100658421.95, 74353943.40]
JO_PRODUK1 = {'pati': [932.0524, 953.8959, 726.0757], 'tepung': [761.6059, 805.8151, 599.0717]}
TARIF_TAHAP1, TARIF_TEPUNG = 120, 150
TAMBAH_T3 = [x * (TARIF_TEPUNG - TARIF_TAHAP1) * IDX_UPAH for x in KELUAR_KEMAS1['tepung']]       # 1.303.409 / 1.379.069 / 1.025.249


# ---------------- alat ----------------
def jalan(kode, paket, tambah):
    d = tempfile.mkdtemp(prefix='sisa_'); m = os.path.join(d, 'm'); shutil.copytree(f'/home/claude/backtest/{kode}/masukan', m)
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


def tambah(a, b): return [x + y for x, y in zip(a, b)]


# ---------------- skenario ----------------
def uji_e2(paket):
    E = 'L2.E2.'; s = 's=oven'
    dasar = [(E + 'SHIFT', s, 1), (E + 'ORANG_PER_LINI', s, ORANG)]
    J0 = jalan('PRD-03', paket, dasar)
    J1 = jalan('PRD-03', paket, dasar + [(E + 'SHIFT_CADANGAN', s, 1), (E + 'BIAYA_SHIFT_DASAR', s, 30000000)])
    cek('E2 J0 jam orang oven (KUNCI)', f(J0, E + 'JAM_ORANG', s), JAM_ORANG_OVEN)
    cek('E2 J0 jam mesin oven (KUNCI)', f(J0, E + 'JAM_MESIN', s), JAM_MESIN_OVEN)
    cek('E2 J0 tanpa shift tambahan', f(J0, E + 'SHIFT_AKTIF', s), [0, 0, 0])
    cek('E2 J0 jam orang tersedia shift dasar', f(J0, E + 'JAM_ORANG_TERSEDIA', s), JO_TERSEDIA_OVEN)
    cek('E2 J0 jam orang efektif = shift dasar', f(J0, E + 'JAM_ORANG_EFEKTIF', s), JO_TERSEDIA_OVEN)
    cek('E2 J0 cek jam orang', f(J0, E + 'CEK_JAM_ORANG', s), CEK_J0)
    cek('E2 J1 shift tambahan oven dibuka', f(J1, E + 'SHIFT_AKTIF', s), SHIFT_OVEN)
    cek('E2 J1 jam per shift oven', f(J1, E + 'JAM_PER_SHIFT', s), JAM_PER_SHIFT_OVEN)
    cek('E2 J1 jam orang tersedia tetap shift dasar', f(J1, E + 'JAM_ORANG_TERSEDIA', s), JO_TERSEDIA_OVEN)
    cek('E2 J1 jam orang efektif termasuk operator shift tambahan', f(J1, E + 'JAM_ORANG_EFEKTIF', s), JO_EFEKTIF_OVEN)
    cek('E2 J1 cek jam orang memakai jam efektif', f(J1, E + 'CEK_JAM_ORANG', s), CEK_J1)
    for st in ('campur', 'kemas'):
        cek(f'E2 J1 cek jam orang {st} tidak berubah', f(J1, E + 'CEK_JAM_ORANG', 's=' + st), f(J0, E + 'CEK_JAM_ORANG', 's=' + st), 1e-12)
    cek('E2 J1 jam orang oven sama dengan J0', f(J1, E + 'JAM_ORANG', s), f(J0, E + 'JAM_ORANG', s), 1e-12)
    # borongan per produk
    B0 = jalan('PRD-03', paket, [])
    T1 = jalan('PRD-03', paket, [(E + 'TARIF_BORONG_PRODUK', 'p=roti tawar|s=kemas', TARIF_ROTI)])
    T0 = jalan('PRD-03', paket, [(E + 'TARIF_BORONG_PRODUK', 'p=makanan ringan goreng|s=kemas', TARIF_STASIUN3)])
    cek('E2 B0 upah harian + borongan (KUNCI)', f(B0, E + 'UPAH_VARIABEL'),
        tambah(UPAH_HARIAN3, [(a + b) * TARIF_STASIUN3 * IDX_UPAH for a, b in zip(*KELUAR_KEMAS.values())]))
    cek('E2 T1 upah harian + borongan, roti tarif produk', f(T1, E + 'UPAH_VARIABEL'),
        tambah(UPAH_HARIAN3, tambah(BORONG_T1['roti tawar'], BORONG_T1['makanan ringan goreng'])))
    cek('E2 T1 kenaikan upah variabel = keluar kemas roti x 50 x indeks', [a - b for a, b in zip(f(T1, E + 'UPAH_VARIABEL'), f(B0, E + 'UPAH_VARIABEL'))], TAMBAH_T1)  # KUNCI dibulatkan 2 desimal
    cek('E2 T1 selisih tarif roti di kemas', f(T1, E + 'TARIF_BORONG_SELISIH', 'p=roti tawar|s=kemas'), [TARIF_ROTI - TARIF_STASIUN3] * 3)
    cek('E2 T1 selisih tarif makanan ringan di kemas (kosong)', f(T1, E + 'TARIF_BORONG_SELISIH', 'p=makanan ringan goreng|s=kemas'), [0, 0, 0])
    for p in KELUAR_KEMAS:
        cek(f'E2 T1 upah variabel {p}', f(T1, E + 'UPAH_VAR_PRODUK', 'p=' + p), tambah(HARIAN3[p], BORONG_T1[p]))
        harap = tambah(UPAH_PRODUK3[p], TAMBAH_T1) if p == 'roti tawar' else UPAH_PRODUK3[p]
        cek(f'E2 T1 upah langsung {p} (bagian bulanan tidak berubah)', f(T1, E + 'UPAH_PRODUK', 'p=' + p), harap)
    cek('E2 T1 biaya SDM langsung naik sebesar tambahan borongan', f(T1, 'L1.9.BIAYA_SDM', 'k=LANGSUNG'), tambah(SDM_LANGSUNG3, TAMBAH_T1))
    cek('E2 T1 upah langsung habis terbagi', f(T1, E + 'CEK_UPAH_UTUH'), [0, 0, 0], 1e-3)
    beda = [k for k in B0 if k[0].startswith(('L1.', 'L2.')) and k[0] != E + 'TARIF_BORONG_PRODUK' and T0.get(k) != B0[k]]
    cek('E2 T0 tarif produk = tarif stasiun: semua sel sama persis dengan tanpa isian', [len(beda)], [0])
    if beda: print('     ', beda[:5])


def uji_e3(paket):
    E = 'L2.E3.'; s = 's=proses utama'
    B = jalan('PRD-01', paket, [])
    J3 = jalan('PRD-01', paket, [(E + 'ORANG_PER_LINI', s, 1)])
    cek('E3 jam orang proses utama (KUNCI)', f(J3, E + 'JAM_ORANG', s), JO_PROSES, 2e-6)
    cek('E3 shift tambahan proses utama (KUNCI)', f(J3, E + 'SHIFT_AKTIF', s), SHIFT_PROSES)
    cek('E3 J3 jam orang tersedia shift dasar', f(J3, E + 'JAM_ORANG_TERSEDIA', s), JO_TERSEDIA_PROSES)
    cek('E3 J3 jam orang efektif termasuk operator shift tambahan', f(J3, E + 'JAM_ORANG_EFEKTIF', s), JO_EFEKTIF_PROSES)
    cek('E3 J3 cek jam orang', f(J3, E + 'CEK_JAM_ORANG', s), CEK_J3, 2e-6)
    T3 = jalan('PRD-01', paket, [(E + 'TARIF_BORONG_PRODUK', 'p=tepung|s=kemas', TARIF_TEPUNG)])
    cek('E3 B upah harian + borongan (KUNCI)', f(B, E + 'UPAH_VARIABEL'), UPAH_VAR1)
    cek('E3 T3 upah harian + borongan, tepung tarif produk', f(T3, E + 'UPAH_VARIABEL'), tambah(UPAH_VAR1, TAMBAH_T3))
    cek('E3 T3 selisih tarif tepung di kemas', f(T3, E + 'TARIF_BORONG_SELISIH', 'p=tepung|s=kemas'), [TARIF_TEPUNG - TARIF_TAHAP1] * 3)
    cek('E3 T3 selisih tarif pati di kemas (kosong)', f(T3, E + 'TARIF_BORONG_SELISIH', 'p=pati|s=kemas'), [0, 0, 0])
    sdm = tambah(SDM_LANGSUNG1, TAMBAH_T3)
    cek('E3 T3 biaya SDM langsung naik sebesar tambahan borongan', f(T3, 'L1.9.BIAYA_SDM', 'k=LANGSUNG'), sdm)
    jo = [a + b for a, b in zip(*JO_PRODUK1.values())]
    for p in JO_PRODUK1:   # E3: seluruh SDM langsung dibagi menurut jam orang (BP-SKEMA §11)
        cek(f'E3 T3 upah langsung {p} menurut jam orang', f(T3, E + 'UPAH_PRODUK', 'p=' + p), [x * j / t for x, j, t in zip(sdm, JO_PRODUK1[p], jo)], 2e-6)


def semua(p3, p1):
    uji_e2(p3); uji_e3(p1)


MUTASI = [  # (nama, id, teks lama, teks baru)
 ('M1 E2 cek jam orang memakai jam shift dasar', 'L2.E2.CEK_JAM_ORANG', 'L2.E2.JAM_ORANG_EFEKTIF[s]', 'L2.E2.JAM_ORANG_TERSEDIA[s]'),
 ('M2 E2 operator shift tambahan tidak dihitung', 'L2.E2.JAM_ORANG_EFEKTIF', ' + L2.E2.SHIFT_AKTIF[s] *', ' + L1.0.NOL * L2.E2.SHIFT_AKTIF[s] *'),
 ('M3 E2 jam operator shift tambahan dipotong waktu henti', 'L2.E2.JAM_ORANG_EFEKTIF', ' * L1.1.HARI_KERJA', ' * L1.1.HARI_KERJA * (L1.0.SATU - L2.E2.HENTI_PCT[s])'),
 ('M4 E3 cek jam orang memakai jam shift dasar', 'L2.E3.CEK_JAM_ORANG', 'L2.E3.JAM_ORANG_EFEKTIF[s]', 'L2.E3.JAM_ORANG_TERSEDIA[s]'),
 ('M5 E3 operator shift tambahan tidak dihitung', 'L2.E3.JAM_ORANG_EFEKTIF', ' + L2.E3.SHIFT_AKTIF[s] *', ' + L1.0.NOL * L2.E3.SHIFT_AKTIF[s] *'),
 ('M6 E2 upah borongan tanpa selisih tarif produk', 'L2.E2.UPAH_VARIABEL', ' + JUMLAH_s(JUMLAH_p(L2.E2.OUTPUT_STASIUN[p,s: L2.E2.BASIS_UPAH=BORONG] * L2.E2.TARIF_BORONG_SELISIH[p,s]))', ''),
 ('M7 E2 upah variabel per produk memakai tarif stasiun', 'L2.E2.UPAH_VAR_PRODUK', ' + L2.E2.TARIF_BORONG_SELISIH[p,s]', ''),
 ('M8 E2 selisih tarif tidak dikurangi tarif stasiun', 'L2.E2.TARIF_BORONG_SELISIH', ' - L2.E2.TARIF_BORONG[s]', ''),
 ('M9 E3 upah borongan tanpa selisih tarif produk', 'L2.E3.UPAH_VARIABEL', ' + JUMLAH_s(JUMLAH_p(L2.E3.OUTPUT_STASIUN[p,s: L2.E3.BASIS_UPAH=BORONG] * L2.E3.TARIF_BORONG_SELISIH[p,s]))', ''),
 ('M10 E3 tarif produk kosong dibaca nol', 'L2.E3.TARIF_BORONG_SELISIH', 'JIKA(KOSONG(L2.E3.TARIF_BORONG_PRODUK[p,s]), L1.0.NOL, ', 'JIKA(L1.0.NOL, L1.0.NOL, '),
]


def salin_mutasi(paket, i, lama, baru, d):
    p = os.path.join(d, os.path.basename(paket)); shutil.copytree(paket, p); kena = False
    for b in os.listdir(p):
        if not b.startswith('registry-'): continue
        rd = csv.DictReader(open(os.path.join(p, b), encoding='utf-8')); kol = rd.fieldnames; rows = list(rd)
        for r in rows:
            if r['id'] == i and lama in r['rumus']: r['rumus'] = r['rumus'].replace(lama, baru, 1); kena = True
        with open(os.path.join(p, b), 'w', newline='', encoding='utf-8') as fh:
            w = csv.DictWriter(fh, kol); w.writeheader(); w.writerows(rows)
    return p, kena


def mutasi():
    global GAGAL
    hasil = []
    for nama, i, lama, baru in MUTASI:
        d = tempfile.mkdtemp(prefix='mutsisa_')
        p3, k3 = salin_mutasi(PAKET['PRD-03'], i, lama, baru, d)
        p1, k1 = salin_mutasi(PAKET['PRD-01'], i, lama, baru, d)
        if not (k3 or k1): hasil.append((nama, 'TIDAK TERPASANG')); shutil.rmtree(d); continue
        GAGAL = []; so = sys.stdout; sys.stdout = open(os.devnull, 'w')
        try:
            semua(p3, p1); st = 'TERTANGKAP' if GAGAL else 'LOLOS'
        except (SystemExit, KeyError, ValueError) as e:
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
    print(f'UJI SISA: {len(GAGAL)} gagal')
    sys.exit(1 if GAGAL else 0)
