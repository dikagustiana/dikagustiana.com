"""Pemeriksaan revisi 11 PRD-04. Mesin tidak dijalankan; hanya membaca keluaran sebelum (/tmp/dasar11) dan sesudah (/tmp/s7/f) revisi.
(a) semua sel lama sama; (b) BIAYA_DISERAP dihitung dari komponennya menurut kalimat KEBIJAKAN bagian O, lewat dua jalan;
(c) hubungan kontrol TB; (d) tiap mutasi terpasang dan mutasi baru mengubah BIAYA_DISERAP. Pakai: python3 -I periksa_rev11.py"""
import csv, sys
sys.dont_write_bytecode = True
K = 'PRD-04'; D = f'/home/claude/backtest/{K}/'; T = ['2027-01', '2027-02', '2027-03']
ENG = {'E3': ['L2.E3.UPAH_PRODUK', 'L2.E3.ENERGI', 'L2.E3.OVH_PRODUK'], 'E2': ['L2.E2.UPAH_PRODUK', 'L2.E2.ENERGI', 'L2.E2.OVH_PRODUK']}          # engine: komponen biaya konversi per produk
OVH = ['ENERGI', 'OVH_LISTRIK', 'OVH_AIR', 'OVH_PEML_MESIN', 'OVH_PEML_BANG', 'OVH_RT_PABRIK', 'OVH_MUTU', 'OVH_ASURANSI_PABRIK']          # akun TB overhead tunai menurut sifat
NOL = ['KAPITALISASI_BIAYA', 'K3_HAK_BAHAN', 'K3_BEBAN_HAK_BAHAN']          # akun baru yang bernilai nol
MUT = {'L2.E3.BIAYA_KONVERSI': 'L2.E3.ENERGI', 'L2.E2.BIAYA_KONVERSI': 'L2.E2.OVH_PRODUK'}          # mutasi baru: id dan komponen yang hilang
BARU = ['L2.E3.BIAYA_KONVERSI', 'L2.E2.BIAYA_KONVERSI', 'L2.E2.KAPITAL_SDM_TL', 'L2.E2.KAPITAL_STAF', 'L2.E3.BAYAR_HAK_BAHAN', 'L2.E3.PAKAI_HAK_BAHAN', 'L2.E3.HANGUS_HAK_BAHAN', 'L2.E3.SALDO_HAK_BAHAN']        # baris registry baru di hasil.csv
def tabel(p): return list(csv.DictReader(open(p, encoding='utf-8')))
def baca(p, k): return {tuple(r[x] for x in k): r['nilai'] for r in tabel(p)}
def f(x):
    try: return float(x)
    except ValueError: return x
def beda(a, b):
    a, b = f(a), f(b)
    return a != b if isinstance(a, str) or isinstance(b, str) else abs(a - b) > 1e-6
gagal = 0
def cek(nama, ok):
    global gagal
    gagal += not ok; print('LULUS' if ok else 'GAGAL', nama)
# (a)
H0, H1 = (baca(f'/tmp/{x}/{K}/hasil.csv', ('id', 'indeks', 'periode')) for x in ('dasar11', 's7/f'))
T0, T1 = (baca(f'/tmp/{x}/{K}/tb_akhir.csv', ('akun', 'periode')) for x in ('dasar11', 's7/f'))
cek(f'hasil.csv: {len(H0)} sel lama semuanya ada dan sama', all(k in H1 and not beda(v, H1[k]) for k, v in H0.items()))
br = {k[0] for k in H1.keys() - H0.keys()}
cek('hasil.csv: baris baru = ' + ', '.join(sorted(br)), br == set(BARU))
cek(f'tb_akhir.csv: {len(T0)} sel lama semuanya ada dan sama', all(k in T1 and not beda(v, T1[k]) for k, v in T0.items()))
ak = {k[0] for k in T1.keys() - T0.keys()}
cek('tb_akhir.csv: akun baru = ' + ', '.join(sorted(ak)), ak == {'BIAYA_DISERAP'} | set(NOL))
for a in NOL: cek(f'{a} nol di ketiga bulan', all(f(T1[(a, t)]) == 0 for t in T))
# (b)
def jml(i, t): return sum(f(v) for k, v in H1.items() if k[0] == i and k[2] == t and v != '')
def tb(a, t): return f(T1.get((a, t), '0'))
s1 = s2 = 0
for n, t in enumerate(T):
    s1 -= sum(jml(i, t) for isi in ENG.values() for i in isi)
    s2 -= sum(jml(f'L2.{e}.IF_SDM_DISERAP', t) - jml(f'L2.{e}.IDLE', t) for e in ENG)
    m = tb('BIAYA_DISERAP', t); ov = sum(tb(a, t) for a in OVH)
    cek(f'{t} BIAYA_DISERAP dari komponen {s1:.2f}, TB {m:.2f}', abs(s1 - m) < 0.01)
    cek(f'{t} BIAYA_DISERAP dari biaya menurut sifat dikurangi menganggur {s2 - ov:.2f}', abs(s2 - ov - m) < 0.01)
# hitung tangan penuh dari KEBIJAKAN + masukan (hitung_tangan.py), tanpa angka mesin
sys.path.insert(0, D + 'tertutup')
import hitung_tangan as h
R0 = h.hitung(); s = 0
for n, t in enumerate(T):
    s -= sum(v[n] for (i, _), v in R0.items() for isi in ENG.values() if i in isi)
    cek(f'{t} BIAYA_DISERAP hitung tangan dari masukan {s:.2f}', abs(s - tb('BIAYA_DISERAP', t)) < 0.01)
# (c)
J = {r['kunci']: r['jenis'] for r in tabel(D + 'AKUN-TB.csv')}
laba = 0
for t in T:
    laba += jml('L1.15.LABA_BERSIH', t)
    lr = sum(f(x) for (a, p), x in T1.items() if p == t and J[a] in ('pendapatan', 'beban'))
    ner = sum(f(x) for (a, p), x in T1.items() if p == t and J[a] in ('aset', 'liabilitas', 'ekuitas'))
    cek(f'{t} akun neraca {ner:.3f}; akun laba rugi + laba kumulatif = {lr + laba:.2f}, IDLE {tb("IDLE", t):.2f}', abs(ner) < 0.01 and abs(lr + laba - tb('IDLE', t)) < 0.01)
# (d)
import glob
R = {r['id']: r['rumus'] for p in glob.glob(D + 'paket/registry-*.csv') for r in tabel(p)}
mu = tabel(D + 'tertutup/MUTASI.csv')
cek(f'{len(mu)} mutasi: potongan lama ada tepat satu kali', all(r['lama'] and R[r['id']].count(r['lama']) == 1 for r in mu))
for i, komp in MUT.items():
    cek(f'mutasi baru atas {i} ada di daftar dan komponennya ({komp}) tidak nol', any(r['id'] == i for r in mu) and all(jml(komp, t) > 0 for t in T))
print('PERIKSA', 'GAGAL' if gagal else 'LULUS')
