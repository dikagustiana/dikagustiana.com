"""Uji ambang kapasitas (blok shift tambahan E2) pada PRD-03 dengan masukan back test 3 bulan.
Angka harapan dihitung di sini dengan aritmetika biasa dari besaran yang TIDAK disentuh blok (jam mesin, jam tersedia,
hari kerja, jam mesin per produk di oven), lalu dibandingkan dengan keluaran mesin. Tidak ada rumus blok yang disalin.

Skenario:
  A  volume +12%, oven punya 1 shift cadangan, biaya Rp30 juta per shift per bulan (tingkat upah awal, indeks upah 1,05)
  B  volume +75%, 1 shift cadangan  -> cadangan habis, CEK_KAP negatif
  C  volume +75%, 2 shift cadangan  -> 2 shift dibuka
  N  tanpa isian blok              -> hasil sama persis dengan keluaran sebelum blok ada (netral)
Pakai: python3 -I uji_ambang.py [folder paket] [--mutasi]"""
import csv, math, os, shutil, subprocess, sys, tempfile
BT = '/home/claude/backtest/PRD-03'; MESIN = '/home/claude/mesin/hitung.py'
PAKET = next((a for a in sys.argv[1:] if not a.startswith('--')), '/home/claude/kerja/paket/PRD-03')
HK = {'2027-01': 25, '2027-02': 23, '2027-03': 26}        # hari kerja (KUNCI.md, kalender)
HKAL = {'2027-01': 31, '2027-02': 28, '2027-03': 31}
BLN = list(HK); BIAYA, IDX_UPAH, TARIF_PPH, HARI_GAJI = 30_000_000, 1.05, 0.22, 5
JM_UNIT = {'roti tawar': 0.005, 'makanan ringan goreng': 0.006}   # jam mesin oven per unit masuk (isian)
GAGAL = []


def jalan(paket, tambah):
    d = tempfile.mkdtemp(prefix='ambang_'); m = os.path.join(d, 'm'); shutil.copytree(BT + '/masukan', m)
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
    return [float(H[(i, x)][b] or 0) for b in BLN]


def cek(nama, dapat, harap, tol=1e-6):
    ok = all(abs(a - b) <= tol * max(1, abs(b)) for a, b in zip(dapat, harap)) and len(dapat) == len(harap)
    if not ok: GAGAL.append(nama)
    print(('LULUS ' if ok else 'GAGAL ') + nama + ('' if ok else f'\n      dapat {dapat}\n      harap {harap}'))


def skenario(paket, vol, cad, nama):
    dasar = [('L1.17.SKEN_VOL', '', vol)]
    blok = dasar + [('L2.E2.SHIFT_CADANGAN', 's=oven', cad), ('L2.E2.BIAYA_SHIFT_DASAR', 's=oven', BIAYA)]
    A0, A1 = jalan(paket, dasar), jalan(paket, blok)
    E = 'L2.E2.'
    jm, jt = f(A0, E + 'JAM_MESIN', 's=oven'), f(A0, E + 'JAM_TERSEDIA', 's=oven')
    jps = [HK[b] * 8 * 1 * (1 - 0.1) for b in BLN]                       # satu shift: hari kerja x 8 jam x 1 lini x (1 - henti 10%)
    cek(f'{nama} jam tersedia shift dasar = 2 x jam per shift', jt, [2 * x for x in jps])
    kurang = [max(0.0, a - b) for a, b in zip(jm, jt)]
    n = [min(cad, math.ceil(k / j - 1e-12)) for k, j in zip(kurang, jps)]
    biaya = [x * BIAYA * IDX_UPAH for x in n]
    print(f'   {nama}: jam mesin {[round(x, 1) for x in jm]}, tersedia {jt}, kurang {[round(x, 1) for x in kurang]}, shift {n}, biaya {biaya}')
    cek(f'{nama} shift tambahan oven', f(A1, E + 'SHIFT_AKTIF', 's=oven'), n)
    for s in ('campur', 'kemas'): cek(f'{nama} shift tambahan {s} = 0', f(A1, E + 'SHIFT_AKTIF', 's=' + s), [0, 0, 0])
    cek(f'{nama} biaya shift oven', f(A1, E + 'BIAYA_SHIFT', 's=oven'), biaya)
    cek(f'{nama} jam efektif', f(A1, E + 'JAM_EFEKTIF', 's=oven'), [a + k * j for a, k, j in zip(jt, n, jps)])
    cek(f'{nama} cek kapasitas', f(A1, E + 'CEK_KAP', 's=oven'), [min(0.0, a + k * j - m) for a, k, j, m in zip(jt, n, jps, jm)])
    for p, u in JM_UNIT.items():
        bagi = [x * u / m for x, m in zip(f(A0, E + 'INPUT_STASIUN', f'p={p}|s=oven'), jm)]
        harap = [b * s for b, s in zip(biaya, bagi)]
        cek(f'{nama} biaya shift ke {p}', f(A1, E + 'SHIFT_PRODUK', 'p=' + p), harap)
        for i in ('UPAH_PRODUK', 'BIAYA_PROD'):
            cek(f'{nama} kenaikan {i} {p}', [a - b for a, b in zip(f(A1, E + i, 'p=' + p), f(A0, E + i, 'p=' + p))], harap, 1e-9)
        cek(f'{nama} upah variabel {p} tidak berubah', f(A1, E + 'UPAH_VAR_PRODUK', 'p=' + p), f(A0, E + 'UPAH_VAR_PRODUK', 'p=' + p), 1e-12)
        cek(f'{nama} produksi {p} tidak berubah', f(A1, E + 'VOL_PROD', 'p=' + p), f(A0, E + 'VOL_PROD', 'p=' + p), 1e-12)
    d = lambda i, x='': [a - b for a, b in zip(f(A1, i, x), f(A0, i, x))]
    cek(f'{nama} kenaikan biaya SDM langsung', d('L1.9.BIAYA_SDM', 'k=LANGSUNG'), biaya, 1e-9)
    cek(f'{nama} kenaikan utang gaji langsung', d('L1.9.UTANG_GAJI', 'k=LANGSUNG'), [b * HARI_GAJI / HKAL[x] for b, x in zip(biaya, BLN)], 1e-9)
    cek(f'{nama} pendapatan tidak berubah', f(A1, 'L1.15.PENDAPATAN'), f(A0, 'L1.15.PENDAPATAN'), 1e-12)
    # kekekalan biaya: seluruh biaya shift ada di beban pokok (jual + afkir) atau masih di persediaan akhir
    prod = list(JM_UNIT)
    keluar = sum(sum(d(E + i, 'p=' + p)) for p in prod for i in ('HPP', 'AFKIR'))
    sisa = sum(d(E + i, 'p=' + p)[-1] for p in prod for i in ('SALDO_WIP', 'SALDO_JADI'))
    cek(f'{nama} kekekalan: biaya shift = beban pokok + persediaan akhir', [keluar + sisa], [sum(biaya)], 1e-9)
    cek(f'{nama} beban pokok laba rugi naik sebesar yang keluar dari persediaan', [sum(d('L1.15.HPP'))], [keluar], 1e-9)
    dlsp = sum(d('L1.15.LSP'))
    cek(f'{nama} laba sebelum pajak', [dlsp], [-keluar - sum(d('L1.15.KEUANGAN'))], 1e-9)
    cek(f'{nama} PPh badan 22% dari selisih laba', [sum(d('L1.13.PPH'))], [TARIF_PPH * dlsp], 1e-9)
    cek(f'{nama} laba bersih', [sum(d('L1.15.LABA_BERSIH'))], [dlsp * (1 - TARIF_PPH)], 1e-9)
    # kas: upah shift dibayar kecuali yang masih terutang; bunga ikut berubah bila rekening koran berubah
    utang = d('L1.9.UTANG_GAJI', 'k=LANGSUNG')[-1]
    kasneto = d('L1.15.KAS')[-1] - d('L1.12.PINJAMAN', 'f=rekening koran')[-1] - d('L1.12.PINJAMAN', 'f=kredit investasi')[-1]
    cek(f'{nama} kas neto utang bank', [kasneto], [-(sum(biaya) - utang) - sum(d('L1.15.KEUANGAN'))], 1e-9)
    cek(f'{nama} cek upah langsung habis terbagi', f(A1, E + 'CEK_UPAH_UTUH'), [0, 0, 0], 1e-3)
    cek(f'{nama} neraca seimbang', f(A1, 'L1.15.CEK_NERACA'), [0, 0, 0], 1e-3)
    return n


def netral(paket):
    N = jalan(paket, [])
    lama = {}
    for q in csv.DictReader(open(BT + '/keluaran-sebelum-ambang/hasil.csv', encoding='utf-8')):
        lama[(q['id'], q['indeks'], q['periode'])] = q['nilai']
    beda = [k for k, v in lama.items() if k[0] not in ('L2.E2.CEK_KAP',) and N.get((k[0], k[1]), {}).get(k[2]) != v]
    cek(f'N netral: {len(lama)} sel lama sama persis tanpa isian blok', [len(beda)], [0])
    if beda: print('     ', beda[:5])
    cek('N cek kapasitas sama', f(N, 'L2.E2.CEK_KAP', 's=oven'), [float(lama[('L2.E2.CEK_KAP', 's=oven', b)] or 0) for b in BLN], 1e-12)


def semua(paket):
    netral(paket)
    nA = skenario(paket, 0.12, 1, 'A')
    cek('A pola shift: Jan tanpa, Feb dan Mar satu shift', nA, [0, 1, 1])
    nB = skenario(paket, 0.75, 1, 'B'); cek('B cadangan satu shift habis terpakai', nB, [1, 1, 1])
    nC = skenario(paket, 0.75, 2, 'C'); cek('C dua shift dibuka', nC, [2, 2, 2])


MUTASI = [  # (nama, id, teks lama, teks baru)
 ('M1 biaya shift tidak masuk upah per produk', 'L2.E2.UPAH_PRODUK', ' + L2.E2.SHIFT_PRODUK[p]', ''),
 ('M2 biaya shift tidak diekspor ke SDM', 'L2.E2.IF_UPAH_VARIABEL', ' + JUMLAH_s(L2.E2.BIAYA_SHIFT[s])', ''),
 ('M3 jumlah shift tidak dibulatkan ke atas', 'L2.E2.SHIFT_AKTIF', 'BULAT_ATAS(L2.E2.KURANG_JAM[s] / L2.E2.JAM_PER_SHIFT[s])', '(L2.E2.KURANG_JAM[s] / L2.E2.JAM_PER_SHIFT[s])'),
 ('M4 shift melebihi cadangan', 'L2.E2.SHIFT_AKTIF', 'MIN(L2.E2.SHIFT_CADANGAN[s], BULAT_ATAS(', 'MAKS(L2.E2.SHIFT_CADANGAN[s], BULAT_ATAS('),
 ('M5 biaya shift dibagi menurut jam orang', 'L2.E2.SHIFT_PRODUK', 'L2.E2.JAM_MESIN_UNIT[p,s]', 'L2.E2.JAM_ORANG_UNIT[p,s]'),
 ('M6 biaya shift tanpa indeks upah', 'L2.E2.BIAYA_SHIFT', ' * L1.1.IDX_UPAH', ''),
 ('M7 cek kapasitas mengabaikan shift tambahan', 'L2.E2.CEK_KAP', 'L2.E2.JAM_EFEKTIF[s]', 'L2.E2.JAM_TERSEDIA[s]'),
 ('M8 biaya shift ikut dihitung variabel', 'L2.E2.UPAH_VAR_PRODUK', ') * L1.1.IDX_UPAH', ' + L2.E2.SHIFT_PRODUK[p] / L1.1.IDX_UPAH) * L1.1.IDX_UPAH'),
]


def mutasi():
    global GAGAL
    hasil = []
    for nama, i, lama, baru in MUTASI:
        d = tempfile.mkdtemp(prefix='mut_'); p = os.path.join(d, 'p'); shutil.copytree(PAKET, p); kena = False
        for b in os.listdir(p):
            if not b.startswith('registry-'): continue
            rd = csv.DictReader(open(os.path.join(p, b), encoding='utf-8')); kol = rd.fieldnames; rows = list(rd)
            for r in rows:
                if r['id'] == i and lama in r['rumus']: r['rumus'] = r['rumus'].replace(lama, baru, 1); kena = True
            with open(os.path.join(p, b), 'w', newline='', encoding='utf-8') as fh:
                w = csv.DictWriter(fh, kol); w.writeheader(); w.writerows(rows)
        if not kena: hasil.append((nama, 'TIDAK TERPASANG', '')); continue
        GAGAL = []; so = sys.stdout; sys.stdout = open(os.devnull, 'w')
        try:
            semua(p); st = 'TERTANGKAP' if GAGAL else 'LOLOS'
        except (SystemExit, KeyError, ValueError) as e:
            st = 'TERTANGKAP (mesin GALAT)'; GAGAL.append(repr(e)[:80])
        finally: sys.stdout = so
        hasil.append((nama, st + (f' oleh {len(GAGAL)} pemeriksaan' if GAGAL else ''), GAGAL[-1] if 'GALAT' in st else '')); shutil.rmtree(d)
    for n, s, g in hasil: print(f'{s:<34} {n} {g}')
    print(f'MUTASI: {sum(1 for _, s, _ in hasil if s.startswith("TERTANGKAP"))} tertangkap dari {len(hasil)}')
    sys.exit(0 if all(s.startswith('TERTANGKAP') for _, s, _ in hasil) else 1)


if __name__ == '__main__':
    if '--mutasi' in sys.argv: mutasi()
    try: semua(PAKET)
    except KeyError as e: print('GAGAL', e); GAGAL.append(str(e))
    print(f'UJI AMBANG: {len(GAGAL)} gagal')
    sys.exit(1 if GAGAL else 0)
