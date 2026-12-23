"""Revisi 11, paket jenis kalimat. Membuktikan: (a) semua sel lama di hasil.csv dan tb_akhir.csv sama (batas 1e-6) antara keluaran mesin
sebelum revisi (/tmp/dasar11/<KODE>) dan sesudahnya (/tmp/s7/f/<KODE>), kecuali sel yang didaftar; (b) akun TB yang rumusnya berubah, dihitung
dari komponen menurut kalimat KEBIJAKAN, cocok dengan tb_akhir.csv; (c) hubungan kontrol TB di bagian O; (d) kalimat dan rumus registry memberi
angka sama di cabang yang tidak hidup di masukan ini (angka coba-coba); (e) tiap mutasi terpasang tepat sekali. Mesin tidak dijalankan."""
import csv, glob, os, re, sys
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; KODE = os.path.basename(D[:-1])
T = ('2027-01', '2027-02', '2027-03'); E7 = KODE != 'OPS-41'
RECLASS = ('K8_BENCH', 'IDLE') if KODE == 'OPS-63' else ('IDLE',)
HILANG = {'L3.PRD60.PORSI_INTERNAL_C'} if KODE == 'PRD-60' else set()
BARU = {'L2.E7.SDM_TANPA_JAM'} if E7 else {'L2.E6.CEK_HARI_KLAIM'}
gagal = []
def uji(nama, ok, ket=''):
    print('LULUS' if ok else 'GAGAL', '|', nama, ket)
    if not ok: gagal.append(nama)
def tabel(p): return list(csv.DictReader(open(p, encoding='utf-8')))
def baca(p):
    o = {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in tabel(p + 'hasil.csv')}
    o.update({('TB', r['akun'], r['periode']): r['nilai'] for r in tabel(p + 'tb_akhir.csv')}); return o
def angka(x):
    try: return float(x)
    except ValueError: return None
def sama(x, y):
    a, b = angka(x), angka(y)
    return x == y if a is None or b is None else abs(a - b) <= 1e-6
A, B = baca(f'/tmp/dasar11/{KODE}/'), baca(f'/tmp/s7/f/{KODE}/')
REG = {r['id']: r for f in glob.glob(D + 'paket/registry-*.csv') for r in tabel(f)}
# (a)
hilang = {k for k in A if k not in B}; baru = {k for k in B if k not in A}
uji('a. sel lama sama', all(sama(A[k], B[k]) for k in A if k in B), f'{len(A) - len(hilang)} sel dibanding, {sum(not sama(A[k], B[k]) for k in A if k in B)} beda')
uji('a. sel hilang hanya baris yang dihapus, dulu nol', {k[0] for k in hilang} == HILANG and all(not angka(A[k] or '0') for k in hilang), f'{len(hilang)} sel')
uji('a. sel baru hanya baris baru dan bernilai nol', {k[0] for k in baru} == BARU and all(angka(B[k]) == 0 for k in baru), f'{len(baru)} sel')
# (b)
def x(i, t, ix=''): return float(B[(i, ix, t)])
def jml(i, t): return sum(float(z or 0) for k, z in B.items() if k[0] == i and k[2] == t)
def tb(a, t): return float(B[('TB', a, t)])
HK = {r['periode']: float(r['hari_kalender']) for r in tabel(D + 'masukan/periode.csv')}
def klaim(kini, lalu, hari, hk, hk_lalu, januari):  # K-27
    s = kini * min(1, hari / hk)
    if not januari: s += lalu * min(1, max(0, hari - hk) / hk_lalu)
    return s
def tanpa_jam(jam, sdm, porsi): return sdm * porsi if jam == 0 else 0  # K-31 (OPS-63: K-131)
n = c = 0
if not E7:
    for i, t in enumerate(T):
        q = T[i - 1] if i else None
        h = klaim(jml('L2.E6.KLAIM_PULIH', t), jml('L2.E6.KLAIM_PULIH', q) if q else 0, x('L2.E6.HARI_KLAIM', t), HK[t], HK[q] if q else 1, not i)
        n += 1; c += abs(h - tb('ARM_PIUTANG_KLAIM', t)) <= 1e-6 * max(1, abs(h))
    uji('b. akun ARM_PIUTANG_KLAIM menurut K-27', c == n, f'{c} dari {n}')
else:
    kum = 0
    for t in T:
        g = {k[1] for k in B if k[0] == 'L2.E7.POOL_TETAP'}; idle = 0
        for p in g:
            basis = sum(float(z or 0) for k, z in B.items() if k[0] == 'L2.E7.DRIVER_PROYEK' and k[2] == t and p in k[1].split('|'))
            tetap, serap = x('L2.E7.POOL_TETAP', t, p), x('L2.E7.POOL_TETAP', t, p) * x('L2.E7.FAKTOR_SERAP', t)
            idle += tetap - serap + (0 if basis else x('L2.E7.POOL_VAR', t, p) + serap)
        sdm, porsi = x('L1.9.BIAYA_SDM', t, 'k=LANGSUNG'), x('L2.E7.PORSI_BERSAMA', t)
        tj = tanpa_jam(x('L2.E7.JAM_ORANG_TOTAL', t), sdm, porsi); idle += tj
        n += 1; c += abs(idle - x('L2.E7.IDLE', t)) <= 1
        uji(f'b. {t}: upah langsung kontrak + tenaga tanpa jam orang = biaya SDM LANGSUNG x porsi', len(g) == 10 and abs(jml('L2.E7.UPAH_PROYEK', t) + tj - sdm * porsi) <= 1)
        kum += idle + (x('L2.E8.IDLE', t) if KODE == 'OPS-63' else 0)
        n += 1; c += abs(kum - tb('IDLE', t)) <= 1
    uji('b. beban menganggur per bulan dan akun IDLE kumulatif menurut kebijakan', c == n, f'{c} dari {n}')
# (c)
JENIS = {r['kode'] if 'kode' in r else r[list(r)[0]]: list(r.values())[-1] for r in tabel(D + 'AKUN-TB.csv')}
kum = 0
for t in T:
    kum += x('L1.15.LABA_BERSIH', t); lr = nr = 0
    for k, z in B.items():
        if k[0] == 'TB' and k[2] == t:
            if JENIS[k[1]] in ('aset', 'liabilitas', 'ekuitas'): nr += float(z)
            else: lr += float(z)
    sisa = sum(tb(a, t) for a in RECLASS)
    uji(f'c. {t}: akun neraca nol; akun laba rugi + laba bersih kumulatif = ' + ' + '.join(RECLASS), abs(nr) <= 1 and abs(lr + kum - sisa) <= 1, f'{lr + kum:,.0f} lawan {sisa:,.0f}')
# (d)
def rumus_py(i, ganti):
    s = REG[i]['rumus']
    for a, b in ganti: s = s.replace(a, b)
    for a, b in (('L1.0.SATU', '1'), ('L1.0.NOL', '0'), ('MAKS(', 'max('), ('MIN(', 'min('), ('SAMA(', 'sm('), ('JIKA(', 'jk(')): s = s.replace(a, b)
    assert not re.search(r'L[123]\.', s), s
    return lambda **v: eval(s, {'__builtins__': {}, 'min': min, 'max': max, 'jk': lambda q, a, b: a if q else b, 'sm': lambda a, b: a == b, **v})
n = c = 0
if not E7:
    f = rumus_py('L2.E6.PIUTANG_KLAIM', [('JUMLAH_v(L2.E6.KLAIM_PULIH[v])', 'KP'), ('AWAL(KP)', 'KL'), ('AWAL(L1.1.HARI_KAL)', 'HL'), ('L1.1.HARI_KAL', 'HK'), ('L2.E6.HARI_KLAIM', 'H'), ('BULAN_PERTAMA(L1.1.PERIODE)', 'JAN')])
    for h in (0, 20, 28, 30, 31, 45, 59, 60, 90):
        for hk, hl, jan in ((31, 31, True), (28, 31, False), (31, 28, False)):
            n += 1; c += abs(f(KP=700.0, KL=300.0, H=h, HK=hk, HL=hl, JAN=jan) - klaim(700, 300, h, hk, hl, jan)) < 1e-9
else:
    f = rumus_py('L2.E7.SDM_TANPA_JAM', [('L2.E7.JAM_ORANG_TOTAL', 'JO'), ('L1.9.BIAYA_SDM[k=LANGSUNG]', 'SDM'), ('L2.E7.PORSI_BERSAMA', 'P')])
    for jo in (0, 1, 5000):
        for p in (0, 0.35, 1): n += 1; c += abs(f(JO=jo, SDM=900.0, P=p) - tanpa_jam(jo, 900, p)) < 1e-9
    uji('d. tenaga tanpa jam orang ikut beban menganggur dan beban pokok engine', REG['L2.E7.IDLE']['rumus'].endswith(' + L2.E7.SDM_TANPA_JAM') and ' + L2.E7.IDLE + ' in REG['L2.E7.IF_HPP']['rumus'])
uji('d. kalimat lawan rumus registry di angka coba-coba, termasuk cabang yang tidak hidup', c == n, f'{c} dari {n}')
# (e)
M = tabel(D + 'tertutup/MUTASI.csv')
uji('e. tiap mutasi terpasang tepat sekali', all(REG[m['id']]['rumus'].count(m['lama']) == 1 for m in M), f'{len(M)} mutasi')
uji('pos rinci hidup', all((r['id'] in {k[0] for k in B}) for r in tabel(D + 'POS-RINCI.csv')), f"{len(tabel(D + 'POS-RINCI.csv'))} pos")
print('SEMUA LULUS' if not gagal else f'GAGAL: {gagal}'); sys.exit(bool(gagal))
