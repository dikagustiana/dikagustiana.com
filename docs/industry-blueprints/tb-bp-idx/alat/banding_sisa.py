"""Banding hasil.csv mesin per paket terhadap garis dasar, untuk paket kerja kelima "sisa celah" (BP-SKEMA §15, kerja/SISA-CELAH.md).
Pakai: python3 -I banding_sisa.py <folder garis dasar> <folder sesudah> [berkas daftar sel berubah .csv]
Sel = (id, indeks, periode); nilai dibandingkan sebagai teks persis. Paket dibaca dari backtest/<KODE>/paket dan masukan.
Gagal bila:
  - sel garis dasar hilang, kecuali sel anggota semu: nilainya nol atau kosong DAN indeksnya memuat nama dari catatan baris DIMENSI
    engine yang tidak ada di anggota.csv paket (perbaikan mesin: dimensi tanpa anggota benar-benar kosong);
  - nilai berubah, kecuali (a) sel yang dulu GALAT (dicatat sebagai galat kini bernilai), atau (b) L2.E2/E3.CEK_JAM_ORANG di bulan ketika
    SHIFT_AKTIF stasiun yang sama tidak nol dan JAM_ORANG_EFEKTIF lebih besar dari JAM_ORANG_TERSEDIA (operator shift tambahan);
  - ada sel baru di luar baris baru (JAM_ORANG_EFEKTIF, TARIF_BORONG_PRODUK, TARIF_BORONG_SELISIH), atau sel baru bernilai lain dari yang
    netral: TARIF_BORONG_PRODUK kosong, TARIF_BORONG_SELISIH nol, JAM_ORANG_EFEKTIF sama dengan JAM_ORANG_TERSEDIA bila tanpa shift tambahan;
  - sel yang dulu bernilai menjadi GALAT."""
import csv, glob, os, re, sys
from decimal import Decimal
sys.path.insert(0, '/home/claude/mesin')
from hitung import anggota_dari_catatan, norm

A, B = sys.argv[1], sys.argv[2]
OUT = sys.argv[3] if len(sys.argv) > 3 else None
BT = '/home/claude/backtest'
BARU = re.compile(r'^L2\.E[23]\.(JAM_ORANG_EFEKTIF|TARIF_BORONG_PRODUK|TARIF_BORONG_SELISIH)$')
CEK = re.compile(r'^L2\.(E[23])\.CEK_JAM_ORANG$')


def muat(f): return {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in csv.DictReader(open(f, encoding='utf-8'))}
def d(v): return Decimal(v) if v not in ('', 'GALAT') else None
def nol(v): return v == '' or (v != 'GALAT' and Decimal(v) == 0)


def semu(k):
    """Nama dari catatan baris DIMENSI engine yang tidak terdaftar di anggota.csv paket."""
    resmi = set()
    fa = f'{BT}/{k}/masukan/anggota.csv'
    if os.path.exists(fa): resmi = {norm(r['anggota']) for r in csv.DictReader(open(fa, encoding='utf-8'))}
    out = set()
    for f in glob.glob(f'{BT}/{k}/paket/registry-L2-E*.csv'):
        for r in csv.DictReader(open(f, encoding='utf-8')):
            if r['tipe'] == 'DIMENSI':
                out |= {norm(a) for a in anggota_dari_catatan(r['catatan']) if norm(a) not in resmi}
    return out


gagal, daftar, tot = 0, [], dict(hilang=0, berubah=0, pulih=0, baru=0)
for k in sorted(x for x in os.listdir(A) if os.path.isfile(os.path.join(A, x, 'hasil.csv'))):
    a, fb = muat(os.path.join(A, k, 'hasil.csv')), os.path.join(B, k, 'hasil.csv')
    if not os.path.exists(fb): print(k, 'GAGAL: tidak ada hasil sesudah'); gagal += 1; continue
    b = muat(fb); salah, sm = [], semu(k); n = dict(hilang=0, berubah=0, pulih=0, baru=0)
    for c, v in a.items():
        if c not in b:
            idx = {norm(p.split('=', 1)[1]) for p in c[1].split('|') if '=' in p}
            if nol(v) and idx & sm: n['hilang'] += 1; daftar.append([k, *c, v, '(hilang)', 'anggota semu dari catatan DIMENSI']); continue
            salah.append(('hilang', c, v)); continue
        w = b[c]
        if w == v: continue
        if v == 'GALAT':
            n['pulih'] += 1; daftar.append([k, *c, v, w, 'dulu GALAT kini bernilai']); continue
        if w == 'GALAT': salah.append(('menjadi GALAT', c, v)); continue
        m = CEK.match(c[0])
        if m:
            e = m.group(1)
            sh = b.get((f'L2.{e}.SHIFT_AKTIF', c[1], c[2]), '')
            je, jt = d(b.get((f'L2.{e}.JAM_ORANG_EFEKTIF', c[1], c[2]))), d(a.get((f'L2.{e}.JAM_ORANG_TERSEDIA', c[1], c[2])))
            if sh not in ('', '0') and je is not None and jt is not None and je > jt:
                n['berubah'] += 1; daftar.append([k, *c, v, w, f'shift tambahan terbuka (SHIFT_AKTIF {sh})']); continue
        salah.append(('berubah', c, v, w))
    for c in (x for x in b if x not in a):
        n['baru'] += 1
        if not BARU.match(c[0]): salah.append(('sel baru di luar blok', c)); continue
        kode, e, v = c[0].split('.')[-1], c[0].split('.')[1], b[c]
        if kode == 'TARIF_BORONG_PRODUK' and v != '': salah.append(('tarif produk tidak kosong', c, v))
        if kode == 'TARIF_BORONG_SELISIH' and v != '0': salah.append(('selisih tarif bukan nol', c, v))
        if kode == 'JAM_ORANG_EFEKTIF':
            sh = b.get((f'L2.{e}.SHIFT_AKTIF', c[1], c[2]), '')
            if sh in ('', '0') and d(v) != d(a.get((f'L2.{e}.JAM_ORANG_TERSEDIA', c[1], c[2]))): salah.append(('jam orang efektif beda tanpa shift tambahan', c, v))
    st = 'ok' if not salah else 'GAGAL'
    gagal += st != 'ok'
    for x in n: tot[x] += n[x]
    if st != 'ok' or n['hilang'] or n['berubah'] or n['pulih']:
        print(k, st, ' '.join(f'{x}={y}' for x, y in n.items()) + (f' | {salah[:4]}' if salah else ''))
print('JUMLAH:', ' '.join(f'{x}={y}' for x, y in tot.items()), f'| paket gagal {gagal} dari {len([x for x in os.listdir(A) if os.path.isfile(os.path.join(A, x, "hasil.csv"))])}')
if OUT:
    with open(OUT, 'w', newline='', encoding='utf-8') as h:
        w = csv.writer(h); w.writerow(['paket', 'id', 'indeks', 'periode', 'nilai_lama', 'nilai_baru', 'sebab']); w.writerows(daftar)
sys.exit(1 if gagal else 0)
