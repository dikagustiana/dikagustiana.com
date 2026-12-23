"""Periksa revisi 11 OPS-40 (jenis tb). Hanya membaca berkas; mesin hitung tidak dijalankan.
(a) sel lama sama sebelum dan sesudah revisi; (b) akun HPP dan KAPITALISASI_BUNGA dihitung dari komponen menurut KEBIJAKAN bagian O.2;
(c) hubungan kontrol TB; (d) mutasi masih terpasang tepat satu kali."""
import csv, glob, os, sys
from fractions import Fraction as F
K = 'OPS-40'; D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
LAMA, BARU = f'/tmp/dasar11/{K}/', f'/tmp/s7/f/{K}/'
BATAS = F(1, 10**6); E = 'L2.E5.'; gagal = 0


def baca(p): return list(csv.DictReader(open(p, encoding='utf-8')))
def angka(x):
    try: return F(x)
    except ValueError: return None
def lapor(nama, ok, rinci=''):
    global gagal
    gagal += not ok; print('COCOK' if ok else 'BEDA ', nama, rinci)


# (a)
BOLEH = {'HPP', 'KAPITALISASI_BUNGA'}
for f, kunci in (('hasil.csv', ('id', 'indeks', 'periode')), ('tb_akhir.csv', ('akun', 'periode'))):
    a, b = ({tuple(r[k] for k in kunci): r['nilai'] for r in baca(d + f)} for d in (LAMA, BARU))
    beda = [k for k in a if k not in b or (a[k] != b[k] and (angka(a[k]) is None or angka(b[k]) is None or abs(angka(a[k]) - angka(b[k])) > BATAS))]
    baru = sorted(set(b) - set(a))
    lapor(f'(a) {f}: {len(a) - len(beda)} dari {len(a)} sel lama sama', not beda, beda[:5])
    lapor(f'(a) {f}: sel baru hanya yang didaftar', all(f == 'tb_akhir.csv' and k[0] in BOLEH for k in baru), sorted({k[0] for k in baru}))

H = {}
for r in baca(BARU + 'hasil.csv'): H.setdefault(r['id'], {})[(r['indeks'], r['periode'])] = angka(r['nilai']) or F(0)
TB = {(r['akun'], r['periode']): F(r['nilai']) for r in baca(BARU + 'tb_akhir.csv')}
PER = sorted({p for _, p in TB})
def arus(i, p): return sum((x for (ix, q), x in H[i].items() if q == p), F(0))
def kum(i, p): return sum((arus(i, q) for q in PER if q <= p), F(0))
def cek(ak, p, x, ket=''): lapor(f'{ak} {p} {ket}', abs(TB[(ak, p)] - x) <= BATAS, f'{float(x):.3f} lawan {float(TB[(ak, p)]):.3f}')


# (b) HPP = pemakaian satuan per bahan (jalur tipe + jalur layanan) x harga rata-rata bulan itu, kumulatif
def pakai_rp(p):
    n = F(0)
    for i in ('PAKAI_UNIT', 'PAKAI_LAYANAN'):
        for (ix, q), x in H[E + i].items():
            if q == p:
                m = next(y for y in ix.split('|') if y.startswith('m='))
                n += x * H[E + 'HARGA_RATA'][(m, p)]
    return n
awal = sum((F(r['nilai']) for r in baca(D + 'masukan/saldo_awal.csv') if r['id'] == E + 'SALDO_BAHAN'), F(0))
for p in PER:
    cek('HPP', p, sum(pakai_rp(q) for q in PER if q <= p), '(b) satuan x harga rata-rata')
    cek('HPP', p, awal + kum(E + 'BELI_RP', p) - TB[('PERS_BAHAN', p)], '(b) saldo pembuka + pembelian - persediaan akhir')
    cek('IDLE', p, kum(E + 'IDLE', p), '(b)')
    cek('KAPITALISASI_BUNGA', p, F(0), '(b) blok konsesi kosong')
    cek('K17_UTANG_KONTRAKTOR', p, F(0), '(b) blok konsesi kosong')
    cek('BUNGA_BANK', p, kum('L1.12.BUNGA', p), '(b) bruto')
# akun laba rugi lain menurut tabel O.2 (tabel baru di revisi 11)
LR = {'PENJUALAN': [(E + 'PDPT_KOTOR', -1)], 'K5_PDPT_LAYANAN': [(E + 'PDPT_LAYANAN', -1)], 'POTONGAN': [(E + 'DISKON', 1)], 'KLAIM': [(E + 'KLAIM', 1)],
      'ENERGI': [(E + 'ENERGI_T', 1), (E + 'ENERGI_Q', 1)], 'K5_OPS_LISTRIK': [(E + 'POOL_LISTRIK_POKOK', 1), (E + 'POOL_LISTRIK_GERAK', 1)],
      'K5_OPS_AIR': [(E + 'POOL_AIR_POKOK', 1), (E + 'POOL_AIR_GERAK', 1)], 'K5_OPS_PEML_ALAT': [(E + 'POOL_PEML_ALAT_POKOK', 1), (E + 'POOL_PEML_ALAT_GERAK', 1)],
      'K5_OPS_PEML_BANG': [(E + 'POOL_PEML_BANG', 1)], 'K5_OPS_KEBERSIHAN': [(E + 'POOL_KEBERSIHAN', 1)], 'K5_OPS_MUTU': [(E + 'POOL_MUTU', 1)],
      'K5_OPS_ASURANSI': [(E + 'POOL_ASURANSI', 1)], 'GAJI_POKOK': [('L1.9.GAJI_BULANAN', 1)], 'THR': [('L1.9.THR', 1)], 'BONUS': [('L1.9.BONUS', 1)],
      'BPJS_KES': [('L1.9.KES', 1)], 'BPJS_JHT': [('L1.9.JHT', 1)], 'BPJS_JKK': [('L1.9.JKK', 1)], 'BPJS_JKM': [('L1.9.JKM', 1)], 'BPJS_JP': [('L1.9.JP', 1)],
      'UPAH_HARIAN': [(E + 'UPAH_VARIABEL', 1)], 'IMBALAN': [('L1.9.IMBALAN_KERJA', 1)], 'PENY': [('L1.11.PENY', 1)], 'PENY_ROU': [('L1.12.PENY_ROU', 1)],
      'KIRIM': [('L1.8.KIRIM', 1)], 'KOMISI': [('L1.8.KOMISI', 1)], 'PROMOSI': [('L1.8.PROMOSI', 1)], 'LISTING': [('L1.8.LISTING', 1)],
      'JUAL_KHUSUS': [(E + 'BEBAN_JUAL_LAIN', 1)], 'CKPN_BEBAN': [('L1.14.CKPN_BEBAN', 1)], 'AMORT_PREPAID': [('L1.12.PREPAID_AMORT', 1)],
      'JASA_MANAJEMEN': [('L1.18.ALOKASI_DITERIMA', 1)], 'BUNGA_SEWA': [('L1.12.BUNGA_SEWA', 1)], 'PDPT_BUNGA': [('L1.15.PDPT_BUNGA', -1)],
      'LABA_JUAL_ASET': [('L1.11.LABA_JUAL', -1)], 'LAIN_LAIN': [('L1.15.LAIN_LAIN', -1), (E + 'DEPOSIT_POTONG', -1)], 'PROVISI_BEBAN': [('L1.12.PROVISI_BEBAN', 1)],
      'PAJAK_KINI': [('L1.13.PPH', 1)], 'PAJAK_TANGGUHAN': [('L1.13.PAJAK_TANGGUHAN', 1)]}
for a in {a for a, _ in TB if a.startswith('GA_')}: LR[a] = [('L1.10.' + a[3:], 1)]
ADA = {'HPP', 'IDLE', 'KAPITALISASI_BUNGA', 'BUNGA_BANK'}
JN = {r['kunci']: r['jenis'] for r in baca(D + 'AKUN-TB.csv')}
n = ok = 0
for (a, p), x in TB.items():
    if JN[a] not in ('beban', 'pendapatan') or a in ADA: continue
    y = sum(s * kum(i, p) for i, s in LR.get(a, [])); n += 1
    if abs(x - y) <= BATAS: ok += 1
    else: print('   BEDA', a, p, float(x), float(y))
lapor(f'(b) akun laba rugi lain menurut tabel O.2: {ok} dari {n} sel', ok == n)
# (c)
JENIS = {r['kunci']: r['jenis'] for r in baca(D + 'AKUN-TB.csv')}
for p in PER:
    ner = sum(x for (a, q), x in TB.items() if q == p and JENIS[a] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(x for (a, q), x in TB.items() if q == p and JENIS[a] in ('beban', 'pendapatan'))
    lapor(f'(c) jumlah akun neraca {p} nol', abs(ner) <= BATAS, f'{float(ner):.6f}')
    lapor(f'(c) akun laba rugi {p} = -laba bersih kumulatif + IDLE', abs(lr + kum('L1.15.LABA_BERSIH', p) - TB[('IDLE', p)]) <= BATAS,
          f'sisa {float(lr + kum("L1.15.LABA_BERSIH", p)):.3f}, IDLE {float(TB[("IDLE", p)]):.3f}')
# (d)
sys.path.insert(0, '/home/claude/mesin')
import rumus
REG = {r['id']: r['rumus'] for f in glob.glob(D + 'paket/registry-*.csv') for r in baca(f)}
M = baca(D + 'tertutup/MUTASI.csv'); n = 0
for r in M:
    q = REG[r['id']]; ok = q.count(r['lama']) == 1
    if ok: rumus.parse(q.replace(r['lama'], r['baru']))
    else: print('   tidak tepat satu kali:', r['nama'], q.count(r['lama']))
    n += ok
lapor(f'(d) mutasi terpasang tepat satu kali: {n} dari {len(M)}', n == len(M))
ef = [sum((x * (H[E + 'HARGA_BAHAN'][(next(y for y in ix.split('|') if y.startswith('m=')), p)] - H[E + 'HARGA_RATA'][(next(y for y in ix.split('|') if y.startswith('m=')), p)])
      for (ix, q), x in H[E + 'PAKAI_LAYANAN'].items() if q == p), F(0)) for p in PER]
lapor('(d) mutasi "bahan layanan dinilai dengan harga beli" mengubah akun HPP', any(abs(x) > 1 for x in ef), [round(float(x)) for x in ef])
lapor('(d) mutasi "terjual tidak dibatasi kapasitas" mengubah penjualan (ada permintaan ditolak)', any(x > 0 for x in H[E + 'DITOLAK'].values()))
print('GAGAL:', gagal)
sys.exit(bool(gagal))
