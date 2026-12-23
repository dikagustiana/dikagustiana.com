"""Pemeriksaan revisi 11 untuk OPS-51 (jenis tb). Membaca keluaran mesin sebelum (/tmp/dasar11) dan sesudah (/tmp/s7/f); mesin tidak dijalankan.
(a) semua sel lama sama, kecuali yang didaftar di BEDA_WAJAR; (b) akun yang berubah dihitung ulang menurut kalimat bagian O;
(c) hubungan kontrol TB; (d) tiap mutasi masih terpasang tepat satu kali."""
import csv, sys
from decimal import Decimal as D_
KODE = 'OPS-51'; P = f'/home/claude/backtest/{KODE}/'; LAMA = f'/tmp/dasar11/{KODE}/'; BARU = f'/tmp/s7/f/{KODE}/'
BEDA_WAJAR = {'L3.OPS51.F_GURU', 'L3.OPS51.BIAYA_GURU_KURSI'}          # id baris hasil.csv yang memang berubah
AKUN_BARU = {'HPP', 'KAPITALISASI_BUNGA'}; REKLAS = ['IDLE']
T = ['2027-01', '2027-02', '2027-03']; gagal = 0


def baca(f, kunci): return {tuple(r[k] for k in kunci): r['nilai'] for r in csv.DictReader(open(f, encoding='utf-8'))}
def lapor(nama, ok, n):
    global gagal
    gagal += n - ok; print(f"{'COCOK' if ok == n else 'BEDA '} {nama}: {ok} dari {n}")
def sama(a, b, batas=D_('1e-6')):
    try: return abs(D_(a) - D_(b)) <= batas
    except Exception: return a == b


# (a) sel lama
h0, h1 = (baca(d + 'hasil.csv', ('id', 'indeks', 'periode')) for d in (LAMA, BARU))
t0, t1 = (baca(d + 'tb_akhir.csv', ('akun', 'periode')) for d in (LAMA, BARU))
beda = {k for k in h0 if k not in h1 or not sama(h0[k], h1[k])}
lapor('hasil.csv, sel lama di luar daftar', sum(1 for k in h0 if k[0] not in BEDA_WAJAR and k not in beda), sum(1 for k in h0 if k[0] not in BEDA_WAJAR))
print('      sel yang berubah:', len(beda), sorted({k[0] for k in beda}), '| sel baru:', len(set(h1) - set(h0)))
lapor('id yang berubah = daftar', int({k[0] for k in beda} == set(BEDA_WAJAR)), 1)
lapor('tb_akhir.csv, sel lama', sum(1 for k in t0 if k in t1 and sama(t0[k], t1[k])), len(t0))
lapor('akun baru di TB = daftar', int({a for a, _ in set(t1) - set(t0)} == AKUN_BARU), 1)

# (b) akun HPP menurut kalimat: pemakaian satuan x harga rata-rata, semua bahan bangsal/operasi E5, kumulatif
E = 'L2.E5.'
def jml(i, t): return sum((D_(x) for (a, _, u), x in h1.items() if a == i and u == t), D_(0))
bahan = sorted({ix for (i, ix, _) in h1 if i == E + 'HARGA_RATA'})
awal = sum(D_(r['nilai']) for r in csv.DictReader(open(P + 'masukan/saldo_awal.csv', encoding='utf-8')) if r['id'] == E + 'SALDO_BAHAN')
ok1 = ok2 = ok3 = 0; kum = kbeli = D_(0)
for t in T:
    kum += sum(D_(h1[(E + 'PAKAI_M', m, t)]) * D_(h1[(E + 'HARGA_RATA', m, t)]) for m in bahan); kbeli += jml(E + 'BELI_RP', t)
    ok1 += sama(kum, t1[('HPP', t)]); ok2 += sama(awal + kbeli - D_(t1[('PERS_BAHAN', t)]), t1[('HPP', t)]); ok3 += sama(0, t1[('KAPITALISASI_BUNGA', t)])
    print('      HPP', t, f"{kum:.6f}", 'TB', t1[('HPP', t)])
lapor('HPP = pemakaian x harga rata-rata, kumulatif', ok1, 3); lapor('HPP = saldo pembuka + pembelian - saldo akhir', ok2, 3); lapor('KAPITALISASI_BUNGA nol', ok3, 3)

# pos memo guru menurut kalimat: upah langsung kursi kelas saja; biaya per kursi = itu dibagi kursi tersedia
g = 't=kursi kelas'
lapor('F_GURU = biaya SDM LANGSUNG x porsi jam orang kursi kelas', sum(sama(D_(h1[('L1.9.BIAYA_SDM', 'k=LANGSUNG', t)]) * D_(h1[(E + 'JAM_ORANG_T', g, t)]) / jml(E + 'JAM_ORANG_T', t), h1[('L3.OPS51.F_GURU', '', t)]) for t in T), 3)
lapor('F_GURU = UPAH_T kursi kelas', sum(sama(h1[(E + 'UPAH_T', g, t)], h1[('L3.OPS51.F_GURU', '', t)]) for t in T), 3)
lapor('BIAYA_GURU_KURSI = F_GURU / kursi tersedia', sum(sama(D_(h1[('L3.OPS51.F_GURU', '', t)]) / D_(h1[(E + 'UNIT_TERSEDIA', g, t)]), h1[('L3.OPS51.BIAYA_GURU_KURSI', '', t)]) for t in T), 3)

# (c) kontrol TB
jenis = {r['kunci']: r['jenis'] for r in csv.DictReader(open(P + 'AKUN-TB.csv', encoding='utf-8'))}
print('      jenis akun:', sorted(set(jenis.values())), '| akun TB tanpa jenis:', sorted({a for a, _ in t1} - set(jenis)))
NER = {'aset', 'liabilitas', 'ekuitas'}; on = ol = 0; laba = D_(0)
for t in T:
    laba += jml('L1.15.LABA_BERSIH', t)
    n = sum(D_(x) for (a, u), x in t1.items() if u == t and jenis[a] in NER); l = sum(D_(x) for (a, u), x in t1.items() if u == t and jenis[a] not in NER)
    rek = sum(D_(t1[(a, t)]) for a in REKLAS)
    on += sama(n, 0, D_('0.001')); ol += sama(l, rek - laba, D_('0.001'))
    print('      ', t, 'neraca', f'{n:.3f}', '| laba rugi', f'{l:.3f}', '| - laba kumulatif', f'{-laba:.3f}', '| reklasifikasi', f'{rek:.3f}')
lapor('jumlah akun neraca nol', on, 3); lapor('jumlah akun laba rugi = - laba bersih kumulatif + ' + ' + '.join(REKLAS), ol, 3)

# (d) mutasi
import glob
reg = {r['id']: r['rumus'] for f in glob.glob(P + 'paket/registry-*.csv') for r in csv.DictReader(open(f, encoding='utf-8'))}
mt = list(csv.DictReader(open(P + 'tertutup/MUTASI.csv', encoding='utf-8')))
kali = {m['nama']: reg.get(m['id'], '').count(m['lama']) for m in mt}
lapor('mutasi terpasang tepat satu kali', sum(1 for x in kali.values() if x == 1), len(mt))
print('      bukan satu kali:', {k: x for k, x in kali.items() if x != 1})
hidup = {k[0] for k in h1}; pr = [r['id'] for r in csv.DictReader(open(P + 'POS-RINCI.csv', encoding='utf-8'))]
lapor('id POS-RINCI hidup di keluaran mesin', sum(1 for i in pr if i in hidup), len(pr))
print('SEMUA COCOK' if not gagal else f'GAGAL: {gagal}'); sys.exit(bool(gagal))
