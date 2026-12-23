"""Revisi 11, OPS-33 (jenis tb). (a) Semua sel lama hasil.csv dan tb_akhir.csv sama sebelum dan sesudah revisi, kecuali akun yang didaftar;
(b) akun TB yang berubah atau baru dihitung dari komponennya menurut KALIMAT KEBIJAKAN bagian O.2; (c) hubungan kontrol TB;
(d) tiap mutasi masih terpasang tepat sekali. Mesin tidak dijalankan."""
import csv, glob
D = '/home/claude/backtest/OPS-33/'; A, B = '/tmp/dasar11/OPS-33/', '/tmp/s7/f/OPS-33/'
def rd(p): return list(csv.DictReader(open(p, encoding='utf-8')))
def baca(p): return ({(r['id'], r['indeks'], r['periode']): r['nilai'] for r in rd(p + 'hasil.csv')}, {(r['akun'], r['periode']): r['nilai'] for r in rd(p + 'tb_akhir.csv')})
def sama(x, y):
    try: return abs(float(x) - float(y)) <= 1e-6
    except ValueError: return x == y
(HA, TA), (HB, TB) = baca(A), baca(B)
T = sorted({k[1] for k in TB}); gagal = 0
def cek(nama, ok, ket=''):
    global gagal; gagal += not ok; print('cocok' if ok else 'BEDA ', nama, ket)
# (a)
BERUBAH = {'HPP'}   # akun lama yang memang berganti isi
BARU = {'BIAYA_DISERAP', 'KAPITALISASI_BIAYA', 'KAPITALISASI_BUNGA'}
bh = [k for k in HA if k not in HB or not sama(HA[k], HB[k])]; bt = [k for k in TA if k not in TB or not sama(TA[k], TB[k])]
cek(f'hasil.csv: {len(HA) - len(bh)} dari {len(HA)} sel lama sama', not bh, bh[:5])
cek(f'tb_akhir.csv: {len(TA) - len(bt)} dari {len(TA)} sel lama sama; beda hanya di {sorted({k[0] for k in bt})}', {k[0] for k in bt} == BERUBAH)
cek('akun yang baru muncul: ' + ', '.join(sorted({k[0] for k in TB if k not in TA})), {k[0] for k in TB if k not in TA} == BARU)
cek('baris hasil.csv yang baru: ' + ', '.join(sorted({k[0] for k in HB if k not in HA})), True)
# (b)
def j(i, t): return sum(float(v) for (a, _, u), v in HB.items() if a == i and u == t)
def kum(ids, t): return sum(j(i, u) for i in ids for u in T if u <= t)
ISI = {'BIAYA_DISERAP': (-1, ('L2.E2.UPAH_PRODUK', 'L2.E2.ENERGI', 'L2.E2.OVH_PRODUK')),  # K-133 + K-128 + K-132
       'HPP': (1, ('L2.E1.HPP_BARANG', 'L2.E2.HPP', 'L2.E5.BIAYA_BAHAN_T'))}  # K-28 + K-135 + K-226
for ak, (tanda, ids) in ISI.items():
    for t in T:
        x = tanda * kum(ids, t); cek(f'{ak} {t}', abs(x - float(TB[(ak, t)])) <= 0.01, f'kalimat {x:,.2f} mesin {float(TB[(ak, t)]):,.2f}')
for ak in ('KAPITALISASI_BIAYA', 'KAPITALISASI_BUNGA'):
    cek(f'{ak} nol di ketiga bulan', all(float(TB[(ak, t)]) == 0 for t in T))
# (c)
J = {r['kunci']: r['jenis'] for r in rd(D + 'AKUN-TB.csv')}
for t in T:
    lr = sum(float(v) for (a, u), v in TB.items() if u == t and J[a] in ('beban', 'pendapatan')); nr = sum(float(v) for (a, u), v in TB.items() if u == t and J[a] not in ('beban', 'pendapatan'))
    lb = kum(['L1.15.LABA_BERSIH'], t); i = float(TB[('IDLE', t)])
    cek(f'neraca {t}', abs(nr) <= 0.01, f'jumlah {nr:.6f}'); cek(f'laba rugi {t}', abs(lr + lb - i) <= 0.01, f'akun laba rugi + laba kumulatif = {lr + lb:,.2f}; IDLE = {i:,.2f}')
# (d)
R = {r['id']: r['rumus'] for f in glob.glob(D + 'paket/registry-*.csv') for r in rd(f)}; M = rd(D + 'tertutup/MUTASI.csv')
lepas = [m['nama'] for m in M if R[m['id']].count(m['lama']) != 1]; cek(f'mutasi terpasang: {len(M) - len(lepas)} dari {len(M)}', not lepas, lepas)
print('JUMLAH BEDA:', gagal)
