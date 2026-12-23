"""Pemeriksaan revisi 11 paket OPS-78 (jenis tb). Hanya membaca berkas; mesin tidak dijalankan.
Pakai: python3 -I -B periksa_rev11.py
(a) sel lama sebelum lawan sesudah revisi; (b) akun BIAYA_DISERAP menurut kalimat O.2, dua cara; (c) kontrol TB; (d) mutasi terpasang satu kali."""
import csv, collections, sys
K = 'OPS-78'; D = f'/home/claude/backtest/{K}/'; LAMA = f'/tmp/dasar11/{K}/'; BARU = f'/tmp/s7/f/{K}/'
BATAS = 1e-6; BLN = ['2027-01', '2027-02', '2027-03']; gagal = 0
def baca(p, kunci): return {tuple(r[x] for x in kunci): r['nilai'] for r in csv.DictReader(open(p, encoding='utf-8'))}
def lapor(nama, ok, n):
    global gagal
    print(f'{nama}: {ok} cocok dari {n}'); gagal += ok != n
def sama(a, b):
    try: return abs(float(a) - float(b)) <= BATAS
    except ValueError: return a == b
# (a)
H = baca(BARU + 'hasil.csv', ('id', 'indeks', 'periode')); TB = baca(BARU + 'tb_akhir.csv', ('akun', 'periode'))
H0 = baca(LAMA + 'hasil.csv', ('id', 'indeks', 'periode')); TB0 = baca(LAMA + 'tb_akhir.csv', ('akun', 'periode'))
lapor('(a) hasil.csv, sel lama', sum(k in H and sama(v, H[k]) for k, v in H0.items()), len(H0))
lapor('(a) tb_akhir.csv, sel lama', sum(k in TB and sama(v, TB[k]) for k, v in TB0.items()), len(TB0))
print('    id baru di hasil.csv:', sorted({k[0] for k in H if k not in H0}))
print('    akun baru:', sorted({k[0] for k in TB if k not in TB0}))
AKUN_BARU = {'BIAYA_DISERAP', 'K3_HAK_BAHAN', 'K3_BEBAN_HAK_BAHAN'}
lapor('(a) akun baru hanya yang didaftar', len({k[0] for k in TB if k not in TB0} & AKUN_BARU), len({k[0] for k in TB if k not in TB0} | AKUN_BARU))
# (b)
J = collections.defaultdict(float)
for (i, x, p), v in H.items():
    try: J[(i, p)] += float(v)
    except ValueError: pass
SDM = {p: next(float(v) for (i, x, q), v in H.items() if i == 'L1.9.BIAYA_SDM' and x.split('=')[-1] == 'LANGSUNG' and q == p) for p in BLN}
kum1 = kum2 = kl = ki = 0.0; ok1 = ok2 = okn = okl = okd = 0
JENIS = {r['kunci']: r['jenis'] for r in csv.DictReader(open(D + 'AKUN-TB.csv', encoding='utf-8'))}
for p in BLN:
    # cara 1: komponen per produk; cara 2: seluruh biaya menurut sifat dikurangi kapasitas menganggur
    kum1 -= J[('L2.E3.UPAH_PRODUK', p)] + J[('L2.E3.ENERGI', p)] + J[('L2.E3.OVH_PRODUK', p)]
    kum2 -= SDM[p] * J[('L2.E3.PORSI_BERSAMA', p)] + J[('L2.E3.ENERGI', p)] + J[('L2.E3.POOL_NILAI', p)] + J[('L2.E3.POOL_GERAK_TOTAL', p)] - J[('L2.E3.IDLE', p)]
    t = float(TB[('BIAYA_DISERAP', p)]); print(f'    BIAYA_DISERAP {p}: TB {t:,.2f} | cara 1 {kum1:,.2f} | cara 2 {kum2:,.2f}')
    ok1 += abs(kum1 - t) < 0.01; ok2 += abs(kum2 - t) < 0.01
    # (c)
    ner = sum(float(v) for (a, q), v in TB.items() if q == p and JENIS[a] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(float(v) for (a, q), v in TB.items() if q == p and JENIS[a] in ('beban', 'pendapatan'))
    kl += J[('L1.15.LABA_BERSIH', p)]; idle = float(TB[('IDLE', p)]); ki += sum(J[(i, p)] for i in ('L2.E3.IDLE', 'L2.E10.IDLE'))
    print(f'    kontrol {p}: neraca {ner:,.4f} | laba rugi TB {lr:,.2f} + laba kumulatif {kl:,.2f} = {lr + kl:,.2f} | IDLE {idle:,.2f}')
    okn += abs(ner) < 0.01; okl += abs(lr + kl - idle) < 0.01; okd += abs(ki - idle) < 0.01
lapor('(b) BIAYA_DISERAP, cara 1', ok1, 3); lapor('(b) BIAYA_DISERAP, cara 2', ok2, 3)
lapor('(b) akun hak ambil-atau-bayar nol', sum(float(TB.get((a, p), 0)) == 0 for a in ('K3_HAK_BAHAN', 'K3_BEBAN_HAK_BAHAN') for p in BLN), 6)
lapor('(c) jumlah akun neraca nol', okn, 3); lapor('(c) akun laba rugi + laba kumulatif = IDLE', okl, 3); lapor('(c) akun IDLE menurut kebijakan', okd, 3)
# (d)
import glob
R = {r['id']: r['rumus'] for f in glob.glob(D + 'paket/registry-*.csv') for r in csv.DictReader(open(f, encoding='utf-8'))}
M = list(csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8')))
lapor('(d) mutasi terpasang tepat satu kali', sum(R[r['id']].count(r['lama']) == 1 for r in M), len(M))
lapor('(d) mutasi baru mengubah akun (energi proses lebih dari Rp1)', sum(J[('L2.E3.ENERGI', p)] > 1 for p in BLN), 3)
print('GAGAL' if gagal else 'SEMUA COCOK'); sys.exit(gagal > 0)
