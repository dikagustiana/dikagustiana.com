"""Pemeriksaan revisi 11 paket OPS-62. Membaca keluaran mesin sebelum (/tmp/dasar11) dan sesudah (/tmp/s7/f); mesin tidak dijalankan.
(a) sel yang berubah hanya yang turun dari piutang klaim; (b) kontrol TB di O.2; (c) akun HPP dari bahan; (d) tiap potongan mutasi ada tepat satu kali."""
import csv
K = 'OPS-62'; D = f'/home/claude/backtest/{K}/'
def baca(p): return list(csv.DictReader(open(p, encoding='utf-8')))
def sel(d): return ({(r['id'], r['indeks'], r['periode']): r['nilai'] for r in baca(f'{d}/{K}/hasil.csv')},
                    {(r['akun'], r['periode']): r['nilai'] for r in baca(f'{d}/{K}/tb_akhir.csv')})
def beda(a, b):
    try: return abs(float(a) - float(b)) > 1e-6
    except (TypeError, ValueError): return a != b
H0, T0 = sel('/tmp/dasar11'); H, TB = sel('/tmp/s7/f')
BOLEH = {'L2.E6.PIUTANG_KLAIM', 'L2.E6.IF_ASET_OPS_LAIN', 'L2.IF.ASET_OPS_LAIN', 'L1.15.MK_ASET', 'L1.15.AK_OPERASI', 'L1.15.AK_PENDANAAN', 'L1.15.ARUS_KAS_BERSIH', 'L1.15.KAS',
         'L1.12.KAS_SEBELUM_REVOLVER', 'L1.12.REVOLVER', 'L1.12.PINJAMAN', 'L1.15.TOTAL_ASET', 'L1.15.TOTAL_LIAB', 'L3.OPS79.F_PINJAMAN'}
ub = {k for k in H0 if k not in H or beda(H0[k], H[k])}; ut = {k for k in T0 if k not in TB or beda(T0[k], TB[k])}
assert {k[0] for k in ub} <= BOLEH, {k[0] for k in ub} - BOLEH
assert {k[0] for k in ut} <= {'ARM_PIUTANG_KLAIM', 'KAS', 'UTANG_BANK'}, ut
print(f'(a) sel laporan: {len(H0)} lama, {len(ub)} berubah; TB: {len(T0)} lama, {len(ut)} berubah; baris baru:', sorted({k[0] for k in H if k not in H0}), sorted({k[0] for k in TB if k not in T0}))
J = {r['kunci']: r['jenis'] for r in baca(D + 'AKUN-TB.csv')}; per = sorted({t for _, t in TB}); kum = bahan = 0.0
LR = {a for a in {x for x, _ in TB} if J[a] in ('beban', 'pendapatan')}
print('    jenis akun:', sorted(set(J.values())))
for t in per:
    ner = sum(float(v) for (a, p), v in TB.items() if p == t and a not in LR); lr = sum(float(v) for (a, p), v in TB.items() if p == t and a in LR)
    kum += float(H[('L1.13.LABA_BERSIH', '', t)] if ('L1.13.LABA_BERSIH', '', t) in H else H[('L1.15.LABA_BERSIH', '', t)]); idle = float(TB[('IDLE', t)])
    bahan += sum(float(v) for (i, _, p), v in H.items() if p == t and i in ('L2.E5.BIAYA_BAHAN_T', 'L2.E5.BIAYA_BAHAN_Q'))
    assert abs(ner) < 0.01 and abs(lr - idle + kum) < 0.01 and abs(bahan - float(TB[('HPP', t)])) < 0.01, (t, ner, lr, idle, kum, bahan)
    print(f'(b,c) {t}: akun neraca {ner:.4f}; laba rugi tanpa IDLE + laba kumulatif {lr - idle + kum:.4f}; IDLE {idle:.0f}; HPP {bahan:.2f} cocok')
import glob
reg = {r['id']: r['rumus'] for f in glob.glob(D + 'paket/registry-*.csv') for r in baca(f)}
mut = baca(D + 'tertutup/MUTASI.csv'); salah = [m['nama'] for m in mut if reg[m['id']].count(m['lama']) != 1]
print(f'(d) mutasi: {len(mut)}, potongan tidak tepat satu kali: {salah}')
