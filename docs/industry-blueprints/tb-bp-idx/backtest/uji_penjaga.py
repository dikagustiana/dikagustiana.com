"""Uji penjaga pembagi nol (BP-SKEMA §13) di E2 pada PRD-03, masukan back test 3 bulan.

Angka harapan di bawah DITULIS TANGAN sebelum mesin dijalankan. Sumbernya KUNCI.md PRD-03 (hitung tangan penyusun, md5 kunci
8066396b), dikutip per baris; tidak ada rumus registry atau keluaran mesin yang dipakai untuk membentuk harapan, kecuali selisih
terhadap jalan dasar yang tidak diubah (kolom "selisih").

Kasus kelas a (harga rata-rata tanpa stok), A1: karton tidak dipakai produk mana pun (resep karton nol untuk kedua produk) dan
tidak punya stok awal (saldo awal karton dipindah ke kas supaya neraca pembuka tetap seimbang). Pembagi HARGA_RATA[karton] =
stok awal + beli = nol di ketiga bulan. Sebelum penjaga: galat merambat ke pemakaian, persediaan, laba rugi, neraca.
  Harapan (tangan):
  - karton: harga rata, pemakaian Rp, pembelian Rp, saldo persediaan = 0, 0, 0;
  - tepung terigu harga rata tidak berubah: 9.957,1547 / 10.375,8449 / 10.466,4738 (KUNCI §4.3, §5.3, §6.3);
  - pembelian bahan total = KUNCI dikurangi pembelian karton:
      175.539.765,99 - 7.893.315,30 = 167.646.450,69; 190.373.203,68 - 9.408.802,54 = 180.964.401,14;
      188.006.585,39 - 8.536.030,37 = 179.470.555,02;
  - persediaan bahan akhir = KUNCI dikurangi nilai akhir karton:
      66.423.207,26 - 5.197.960,46 = 61.225.246,80; 85.589.722,74 - 6.549.924,29 = 79.039.798,45;
      77.718.306,64 - 5.916.060,65 = 71.802.245,99;
  - neraca seimbang dan laba bersih bernilai (bukan galat).

Kasus kelas b (alokasi pool yang membagi uang), B1: luas produk nol untuk kedua produk. Pool pemeliharaan bangunan (satu-satunya
pool berbasis luas, tetap, porsi variabel 0%) tidak punya basis. Uang pool itu tidak boleh hilang: seluruh bagian terserapnya
pindah ke kapasitas menganggur.
  Harapan (tangan, KUNCI §4.7, §5.7, §6.7 baris "pemeliharaan bangunan"):
  - alokasi pool itu ke tiap produk = 0;
  - kapasitas menganggur = KUNCI + tetap terserap pool itu:
      3.815.157,69 + 2.880.660,02 = 6.695.817,71; 0 + 3.030.075,00 = 3.030.075,00; 0 + 3.045.225,38 = 3.045.225,38;
  - selisih overhead per produk terhadap jalan dasar = minus alokasi KUNCI:
      roti tawar -1.728.396,01 / -1.818.045,00 / -1.827.135,23; makanan ringan goreng -1.152.264,01 / -1.212.030,00 / -1.218.090,15;
  - overhead variabel per produk (memo) tidak berubah (porsi variabel pool ini 0%) dan bukan galat;
  - cek alokasi 0, neraca seimbang;
  - kekekalan: jumlah kenaikan beban pokok tiga bulan + perubahan persediaan barang dalam proses dan jadi akhir = 0
    (uang hanya berpindah dari persediaan ke beban, tidak hilang).
Jalan dasar D (masukan back test apa adanya): kapasitas menganggur 3.815.157,69 / 0 / 0 dan harga rata tepung sesuai KUNCI (netral).

Pakai: python3 -I uji_penjaga.py [folder paket] [--mutasi]
--mutasi merusak tiap penjaga yang diuji di salinan paket; setiap mutasi harus membuat uji gagal."""
import csv, math, os, shutil, subprocess, sys, tempfile

BT = '/home/claude/backtest/PRD-03'; MESIN = '/home/claude/mesin/hitung.py'
PAKET = next((a for a in sys.argv[1:] if not a.startswith('--')), '/home/claude/kerja/paket/PRD-03')
BLN = ['2027-01', '2027-02', '2027-03']
E = 'L2.E2.'
GAGAL = []

# ---------- harapan hitung tangan (ditulis sebelum mesin dijalankan) ----------
H_TEPUNG_RATA = [9957.1547, 10375.8449, 10466.4738]
H_A1_BELI_TOTAL = [167_646_450.69, 180_964_401.14, 179_470_555.02]
H_A1_SALDO_BAHAN = [61_225_246.80, 79_039_798.45, 71_802_245.99]
H_D_IDLE = [3_815_157.69, 0.0, 0.0]
H_B1_IDLE = [6_695_817.71, 3_030_075.00, 3_045_225.38]
H_B1_DOVH = {'roti tawar': [-1_728_396.01, -1_818_045.00, -1_827_135.23],
             'makanan ringan goreng': [-1_152_264.01, -1_212_030.00, -1_218_090.15]}
NOL3 = [0.0, 0.0, 0.0]
TOL_RP = 0.006        # KUNCI dibulatkan dua desimal
TOL_TARIF = 0.00006   # harga rata KUNCI empat desimal
PRODUK = list(H_B1_DOVH)
SALDO_KARTON = 5_600_000  # saldo awal karton (masukan), dipindah ke kas di A1


def jalan(paket, ganti_isian=None, ganti_saldo=None):
    d = tempfile.mkdtemp(prefix='penjaga_'); m = os.path.join(d, 'm'); shutil.copytree(BT + '/masukan', m)
    for nama, ganti in (('isian.csv', ganti_isian), ('saldo_awal.csv', ganti_saldo)):
        if not ganti: continue
        f = os.path.join(m, nama); rows = list(csv.reader(open(f, encoding='utf-8')))
        sisa = dict(ganti)
        for r in rows:
            k = (r[0], r[1])
            if k in sisa: r[-1] = str(sisa.pop(k))
        if sisa: raise SystemExit(f'{nama}: kunci tidak ada {sorted(sisa)}')
        with open(f, 'w', newline='', encoding='utf-8') as h: csv.writer(h).writerows(rows)
    r = subprocess.run(['python3', '-I', MESIN, paket, m, d + '/k'], capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr[-800:])
    H = {}
    for q in csv.DictReader(open(d + '/k/hasil.csv', encoding='utf-8')):
        H.setdefault((q['id'], q['indeks']), {})[q['periode']] = q['nilai']
    shutil.rmtree(d)
    return H


def f(H, i, x=''):
    if (i, x) not in H: raise KeyError(f'{i}[{x}] tidak ada di keluaran mesin')
    out = []
    for b in BLN:
        v = H[(i, x)][b]
        out.append(float('nan') if v == 'GALAT' else float(v or 0))
    return out


def cek(nama, dapat, harap, tol):
    ok = len(dapat) == len(harap) and all(not math.isnan(a) and abs(a - b) <= tol for a, b in zip(dapat, harap))
    if not ok: GAGAL.append(nama)
    print(('LULUS ' if ok else 'GAGAL ') + nama + ('' if ok else f'\n      dapat {dapat}\n      harap {harap}'))


def sel(H, i, x=''): return f(H, i, x)


def kasus(paket):
    D = jalan(paket)
    cek('D netral: kapasitas menganggur dasar = KUNCI', sel(D, E + 'IDLE'), H_D_IDLE, TOL_RP)
    cek('D netral: harga rata tepung terigu = KUNCI', sel(D, E + 'HARGA_RATA', 'm=tepung terigu'), H_TEPUNG_RATA, TOL_TARIF)

    # ---- kelas a ----
    A1 = jalan(paket,
               ganti_isian={(E + 'RESEP', 'p=roti tawar|m=karton'): 0, (E + 'RESEP', 'p=makanan ringan goreng|m=karton'): 0},
               ganti_saldo={(E + 'STOK_UNIT', 'm=karton'): 0, (E + 'SALDO_BAHAN', 'm=karton'): 0, ('L1.15.KAS', ''): 300_000_000 + SALDO_KARTON})
    for i in ('HARGA_RATA', 'PAKAI_RP', 'BELI_RP', 'SALDO_BAHAN'):
        cek(f'A1 karton {i} = 0 (pembagi stok awal + beli nol)', sel(A1, E + i, 'm=karton'), NOL3, TOL_RP)
    cek('A1 harga rata tepung terigu tidak berubah', sel(A1, E + 'HARGA_RATA', 'm=tepung terigu'), H_TEPUNG_RATA, TOL_TARIF)
    cek('A1 pembelian bahan total = KUNCI - pembelian karton', sel(A1, E + 'IF_BELI'), H_A1_BELI_TOTAL, TOL_RP)
    sb = [sum(v) for v in zip(*(sel(A1, E + 'SALDO_BAHAN', 'm=' + m) for m in ('tepung terigu', 'gula', 'minyak goreng', 'kemasan primer', 'karton')))]
    cek('A1 persediaan bahan akhir = KUNCI - nilai akhir karton', sb, H_A1_SALDO_BAHAN, TOL_RP)
    cek('A1 neraca seimbang', sel(A1, 'L1.15.CEK_NERACA'), NOL3, 1e-3)
    lb = sel(A1, 'L1.15.LABA_BERSIH')
    cek('A1 laba bersih bernilai (bukan galat)', [0.0 if not math.isnan(v) else v for v in lb], NOL3, 0)

    # ---- kelas b ----
    B1 = jalan(paket, ganti_isian={(E + 'LUAS_PRODUK', 'p=' + p): 0 for p in PRODUK})
    for p in PRODUK:
        cek(f'B1 alokasi pemeliharaan bangunan ke {p} = 0', sel(B1, E + 'ALOKASI', f'g=pemeliharaan bangunan|p={p}'), NOL3, TOL_RP)
        d = [a - b for a, b in zip(sel(B1, E + 'OVH_PRODUK', 'p=' + p), sel(D, E + 'OVH_PRODUK', 'p=' + p))]
        cek(f'B1 selisih overhead {p} = minus alokasi KUNCI', d, H_B1_DOVH[p], TOL_RP)
        dv = [a - b for a, b in zip(sel(B1, E + 'OVH_VAR_PRODUK', 'p=' + p), sel(D, E + 'OVH_VAR_PRODUK', 'p=' + p))]
        cek(f'B1 overhead variabel {p} tidak berubah (memo, bukan galat)', dv, NOL3, TOL_RP)
    cek('B1 kapasitas menganggur = KUNCI + tetap terserap pool tanpa basis', sel(B1, E + 'IDLE'), H_B1_IDLE, TOL_RP)
    cek('B1 cek alokasi habis', sel(B1, E + 'CEK_ALOKASI'), NOL3, 1e-3)
    cek('B1 neraca seimbang', sel(B1, 'L1.15.CEK_NERACA'), NOL3, 1e-3)
    dh = sum(a - b for a, b in zip(sel(B1, 'L1.15.HPP'), sel(D, 'L1.15.HPP')))
    dp = sum(sel(B1, E + i, 'p=' + p)[-1] - sel(D, E + i, 'p=' + p)[-1] for p in PRODUK for i in ('SALDO_WIP', 'SALDO_JADI'))
    cek('B1 kekekalan: kenaikan beban pokok + perubahan persediaan akhir = 0', [dh + dp], [0.0], 1e-3)


MUTASI = [  # (nama, id, teks lama, teks baru) di salinan paket
    ('M1 penjaga harga rata dicabut', 'registry-L2-E2.csv', E + 'HARGA_RATA',
     'JIKA(AWAL(L2.E2.STOK_UNIT[m]) + L2.E2.BELI_UNIT[m], ', '(', ', L1.0.NOL)', ')'),
    ('M2 penjaga harga rata memberi satu', 'registry-L2-E2.csv', E + 'HARGA_RATA', ', L1.0.NOL)', ', L1.0.SATU)', None, None),
    ('M3 penjaga alokasi dicabut', 'registry-L2-E2.csv', E + 'ALOKASI',
     'JIKA(JUMLAH_p(L2.E2.DRIVER_PRODUK[g,p]), ', '(', ', L1.0.NOL)', ')'),
    ('M4 alokasi tanpa basis tetap dibagi ke produk', 'registry-L2-E2.csv', E + 'ALOKASI',
     ', L1.0.NOL)', ', L2.E2.POOL_VAR[g] + L2.E2.TETAP_DISERAP[g])', None, None),
    ('M5 sisa pool tanpa basis tidak masuk menganggur', 'registry-L2-E2.csv', E + 'IDLE',
     ' + JUMLAH_g(JIKA(JUMLAH_p(L2.E2.DRIVER_PRODUK[g,p]), L1.0.NOL, L2.E2.POOL_VAR[g] + L2.E2.TETAP_DISERAP[g]))', '', None, None),
    ('M6 sisa pool tanpa basis hanya bagian variabel', 'registry-L2-E2.csv', E + 'IDLE',
     'L1.0.NOL, L2.E2.POOL_VAR[g] + L2.E2.TETAP_DISERAP[g]))', 'L1.0.NOL, L2.E2.POOL_VAR[g]))', None, None),
    ('M7 penjaga overhead variabel dicabut', 'registry-L2-E2.csv', E + 'OVH_VAR_PRODUK',
     'JIKA(JUMLAH_p(L2.E2.DRIVER_PRODUK[g,p]), ', '', ', L1.0.NOL)', ''),
]


def mutasi():
    tangkap = 0
    for nama, berkas, i, l1, b1, l2, b2 in MUTASI:
        d = tempfile.mkdtemp(prefix='mutpenjaga_'); p = os.path.join(d, 'paket'); shutil.copytree(PAKET, p)
        fn = os.path.join(p, berkas); rd = csv.DictReader(open(fn, encoding='utf-8')); kol, rows = rd.fieldnames, list(rd)
        r = next(r for r in rows if r['id'] == i)
        assert r['rumus'].count(l1) == 1, (nama, r['rumus'])
        s = r['rumus'].replace(l1, b1)
        if l2 is not None:
            k = s.rfind(l2); assert k >= 0, nama; s = s[:k] + b2 + s[k + len(l2):]
        r['rumus'] = s
        with open(fn, 'w', newline='', encoding='utf-8') as h:
            w = csv.DictWriter(h, fieldnames=kol); w.writeheader(); w.writerows(rows)
        GAGAL.clear()
        try:
            kasus(p); ok = bool(GAGAL)
        except SystemExit as e:
            ok = True; GAGAL.append(f'mesin berhenti: {str(e)[:80]}')
        shutil.rmtree(d)
        tangkap += ok
        print(f'=== {nama}: {"TERTANGKAP" if ok else "LOLOS"} ({len(GAGAL)} pemeriksaan gagal)\n')
    print(f'MUTASI: {tangkap} dari {len(MUTASI)} tertangkap')
    return tangkap == len(MUTASI)


if __name__ == '__main__':
    if '--mutasi' in sys.argv:
        sys.exit(0 if mutasi() else 1)
    kasus(PAKET)
    print(f'\nHASIL: {len(GAGAL)} gagal' + (f': {GAGAL}' if GAGAL else ''))
    sys.exit(1 if GAGAL else 0)
