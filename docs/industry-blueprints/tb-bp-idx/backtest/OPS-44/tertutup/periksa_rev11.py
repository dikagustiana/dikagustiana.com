"""Revisi 11 OPS-44: (a) sel yang berubah antara /tmp/dasar11 dan /tmp/s7/f dibandingkan dengan hitung_tangan.py; (b) hubungan kontrol TB
(neraca nol; laba rugi = IDLE - laba bersih kumulatif); (c) tiap potongan mutasi ada tepat satu kali; (d) cek hari klaim. Mesin tidak dijalankan."""
import csv, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hitung_tangan as h
D = h.D; T = h.T
def baca(p):
    o = {(r['id'], h.norm(r['indeks']), r['periode']): r['nilai'] for r in csv.DictReader(open(p + 'hasil.csv', encoding='utf-8'))}
    o.update({('AKUN:' + r['akun'], '', r['periode']): r['nilai'] for r in csv.DictReader(open(p + 'tb_akhir.csv', encoding='utf-8'))})
    return o
A, B = baca('/tmp/dasar11/OPS-44/'), baca(h.KEL); gagal = 0
R = {(i, h.norm(ix), t): x for (i, ix), d in h.hitung().items() for t, x in d.items()}
def angka(x):
    try: return float(x or 0)
    except ValueError: return x
def lain(a, b): return a != b if isinstance(a, str) or isinstance(b, str) else abs(a - b) > 1e-6
ubah = [k for k in B if k in A and lain(angka(A[k]), angka(B[k]))]; baru = [k for k in B if k not in A]; hilang = [k for k in A if k not in B]
ada = [k for k in ubah + baru if k in R]; cocok = [k for k in ada if h.sama(B[k], R[k])]
print(f'sel lama {len(A)}, hilang {len(hilang)}, berubah {len(ubah)}, baru {len(baru)}')
print(f'(a) sel berubah atau baru yang punya hitung tangan: {len(cocok)} cocok dari {len(ada)}')
print('    berubah tetapi tidak dihitung tangan (memo atau penjumlah ulang):', sorted({k[0] for k in ubah + baru if k not in R}))
pos = {r['id'] for f in ('POS-LAPORAN.csv', 'POS-RINCI.csv') for r in csv.DictReader(open(D + f, encoding='utf-8'))}
kurang = [k for k in ubah if k not in R and (k[0] in pos or k[0].startswith('AKUN:'))]
print('    di antaranya pos laporan, pos rinci, atau akun TB:', kurang); gagal += bool(kurang or hilang or len(cocok) != len(ada))
print('(b) hubungan kontrol TB')
# akun laba rugi = daftar tabel O.2 (arus); akun pajak dibayar di muka PPN_MASUK dan PPH25 adalah neraca
NERACA = {'KAS', 'PIUTANG', 'CKPN', 'PREPAID', 'UM_BELI', 'ARM_PERS_OPS', 'ARM_PIUTANG_KLAIM', 'ARM_ASET_UNIT', 'ASET_KONTRAK', 'LIAB_KONTRAK', 'PIUTANG_RETENSI', 'UM_KONTRAK', 'PROVISI_PEMELIHARAAN',
          'ASET_TETAP', 'AKUM', 'ADP', 'ROU', 'LIAB_SEWA', 'ASET_PAJAK_TANGGUHAN', 'UTANG_USAHA', 'UTANG_LAIN', 'AKRUAL', 'UTANG_GAJI', 'UTANG_BPJS', 'UTANG_THR', 'UTANG_BONUS', 'LIAB_IMBALAN', 'PROVISI',
          'UTANG_BANK', 'MODAL', 'AKUM_OCI', 'SALDO_LABA', 'PPN_MASUK', 'UTANG_PPN', 'PPH25', 'UTANG_PPH'}
lb = 0.0
for t in T:
    tb = {k[0][5:]: angka(x) for k, x in B.items() if k[0].startswith('AKUN:') and k[2] == t}
    n = sum(x for a, x in tb.items() if a in NERACA); l = sum(x for a, x in tb.items() if a not in NERACA)
    lb += angka(B[('L1.15.LABA_BERSIH', '', t)]); s = l - (tb['IDLE'] - lb); gagal += abs(n) > 1 or abs(s) > 1
    print(f"    {t}: akun neraca {n:.2f}; laba rugi {l:,.0f}; IDLE {tb['IDLE']:,.0f}; laba bersih kumulatif {lb:,.0f}; sisa {s:.2f}")
rum = {r['id']: r['rumus'] for f in glob.glob(D + 'paket/registry-*.csv') for r in csv.DictReader(open(f, encoding='utf-8'))}
mut = list(csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8')))
buruk = [(m['nama'], rum[m['id']].count(m['lama'])) for m in mut if rum[m['id']].count(m['lama']) != 1]
print(f'(c) mutasi {len(mut)}, potongan tidak tepat satu kali: {buruk}'); gagal += bool(buruk)
ck = [angka(B[('L2.E6.CEK_HARI_KLAIM', '', t)]) for t in T]; print('(d) cek hari klaim:', ck); gagal += ck != [0, -1, -1]
print('LULUS' if not gagal else 'GAGAL'); sys.exit(bool(gagal))
