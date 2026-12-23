"""Banding hasil.csv mesin per paket terhadap garis dasar, untuk paket kerja ketujuh "sisa registry Fase 7" (BP-SKEMA §17,
kerja/SISA-REGISTRY-7.md).
Pakai: python3 -I banding_sisa7.py <folder garis dasar> <folder sesudah> [berkas daftar sel berubah .csv]
Sel = (id, indeks, periode); nilai dibandingkan sebagai teks persis. Tidak ada toleransi: selisih yang diizinkan dihitung ulang persis
(Decimal) dari sel lain keluaran sesudah.
Gagal bila ada sel hilang, sel baru, sel yang dulu bernilai menjadi GALAT, atau nilai berubah di luar sel yang dituju butir:
  A  L2.E2/E3.HC_STASIUN[s] di bulan dengan SHIFT_AKTIF[s] tidak nol: nilai baru harus = lama + SHIFT_AKTIF x ORANG_PER_LINI x LINI;
     L2.E2/E3.IF_HC_BUTUH = jumlah HC_STASIUN engine itu; L2.IF.HC_BUTUH = jumlah IF_HC_BUTUH semua engine dalam paket (lama + selisih);
     L1.9.CEK_HC = MIN(0, HC[k=LANGSUNG] + L2.IF.HC_HARIAN - L2.IF.HC_BUTUH) dengan kebutuhan baru.
  B  sel baru hanya dari baris kemasan lain PRD-14, PRD-21, PRD-23, dengan nilai netral (SEL_BARU_B, NETRAL_B).
  C  sel yang dulu GALAT hanya boleh menjadi bernilai di CEK yang dijaga (aturan_c), dengan nilai sisi lain cek.
  D  (lihat aturan_d) sel memo food cost teoretis OPS-33."""
import csv, os, re, sys
from decimal import Decimal

A, B = sys.argv[1], sys.argv[2]
OUT = sys.argv[3] if len(sys.argv) > 3 else None


def muat(f): return {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in csv.DictReader(open(f, encoding='utf-8'))}
def d(v): return Decimal(v) if v not in ('', 'GALAT', None) else Decimal(0)


HC = re.compile(r'^L2\.(E2|E3)\.HC_STASIUN$')
IFB = re.compile(r'^L2\.(E2|E3)\.IF_HC_BUTUH$')


def aturan_a(k, c, v, w, a, b):
    """Kembalikan alasan bila perubahan sel c dari v ke w sah menurut butir A, selain itu None."""
    i, x, p = c
    m = HC.match(i)
    if m:
        e = m.group(1); sh = d(b.get((f'L2.{e}.SHIFT_AKTIF', x, p)))
        if sh == 0: return None
        harap = d(v) + sh * d(b.get((f'L2.{e}.ORANG_PER_LINI', x, p))) * d(b.get((f'L2.{e}.LINI', x, p)))
        return f'A shift tambahan terbuka (SHIFT_AKTIF {sh})' if d(w) == harap else None
    m = IFB.match(i)
    if m:
        e = m.group(1)
        s = sum((d(val) for (ii, xx, pp), val in b.items() if ii == f'L2.{e}.HC_STASIUN' and pp == p), Decimal(0))
        return 'A jumlah kebutuhan operator engine' if d(w) == s else None
    if i == 'L2.IF.HC_BUTUH':
        sel = sum((d(b[c2]) - d(a.get(c2)) for c2 in b if IFB.match(c2[0]) and c2[2] == p), Decimal(0))
        return 'A kebutuhan operator lapis umum' if sel != 0 and d(w) == d(v) + sel else None
    if i == 'L1.9.CEK_HC':
        harap = min(Decimal(0), d(b.get(('L1.9.HC', 'k=LANGSUNG', p))) + d(b.get(('L2.IF.HC_HARIAN', '', p))) - d(b.get(('L2.IF.HC_BUTUH', '', p))))
        berubah_butuh = b.get(('L2.IF.HC_BUTUH', '', p)) != a.get(('L2.IF.HC_BUTUH', '', p))
        return 'A cek operator dengan kebutuhan baru' if berubah_butuh and d(w) == harap else None
    return None


def aturan_c(k, c, w, b):
    """Butir C: sel CEK yang dulu GALAT karena pembagi nol kini bernilai sisi lain cek (pembagian dijaga menjadi nol)."""
    i, x, p = c
    if i == 'L3.OPS37.CEK_BBM_KM' and d(b.get(('L3.OPS37.KM_GPS', x, p))) == 0:
        return 'C penjaga baku di CEK: pembagi km nol, cek = minus standar solar' if d(w) == -d(b.get(('L2.E6.STANDAR', x + '|m=solar', p))) else None
    if i == 'L3.PRD19.CEK_PCS' and d(b.get(('L3.PRD19.PCS_PER_UNIT', x, p))) == 0:
        return 'C penjaga baku di CEK: pcs per unit kosong, cek = volume produksi' if d(w) == d(b.get(('L2.E3.VOL_PROD', x, p))) else None
    return None


def aturan_d(k, c, v, w, a, b):
    """Butir D: memo food cost teoretis OPS-33 memakai harga bahan engine BOM untuk semua bahan. Selisih yang diizinkan dihitung persis."""
    if k != 'OPS-33': return None
    i, x, p = c; K = 'L3.OPS33.'
    def tambah(pp):  # kenaikan biaya resep per porsi produk pp = jumlah resep x harga bahan beli langsung
        return sum((d(b[(r, xx, t)]) * d(b.get(('L2.E2.HARGA_BAHAN', xx.split('|')[1], p)))
                    for (r, xx, t) in b if r == 'L2.E2.RESEP' and t == p and xx.startswith(pp + '|')
                    and b.get((K + 'ASAL_BAHAN', xx.split('|')[1], p), '').upper() == 'BELI'), Decimal(0))
    if i == K + 'BIAYA_RESEP_PORSI':
        return 'D biaya resep memuat bahan beli langsung' if d(w) - d(v) == tambah(x) else None
    if i == K + 'FOOD_COST_PCT_TEORETIS':
        h = d(b.get(('L2.E2.HARGA_NETO', x, p)))
        return 'D turunan biaya resep' if h and d(w) == d(b[(K + 'BIAYA_RESEP_PORSI', x, p)]) / h else None
    if i in (K + 'FOOD_COST_TEORETIS', K + 'SELISIH_FOOD_COST', K + 'CEK_FOOD_COST'):
        tb = sum((d(b[c2]) * tambah(c2[1]) for c2 in b if c2[0] == 'L2.E2.VOL_JUAL_P' and c2[2] == p), Decimal(0))
        sg = -1 if i == K + 'SELISIH_FOOD_COST' else 1
        return 'D turunan food cost teoretis' if d(w) - d(v) == sg * tb else None
    return None


ATURAN = [aturan_a, aturan_d]
# butir B: sel baru hanya dari baris kemasan lain, bernilai netral (penanda dan isian kosong, resep perantara nol, basis BAGUS)
SEL_BARU_B = re.compile(r'^L3\.PRD(14|21|23)\.(KELOMPOK_KEMASAN|KEMASAN_LAIN_UNIT|KEMASAN_LAIN_RESEP|BASIS_KEMASAN_LAIN)$')
NETRAL_B = {'KELOMPOK_KEMASAN': '', 'KEMASAN_LAIN_UNIT': '', 'KEMASAN_LAIN_RESEP': '0', 'BASIS_KEMASAN_LAIN': 'BAGUS'}

gagal, daftar, tot = 0, [], dict(berubah=0, pulih=0, baru=0)
kode = sorted(x for x in os.listdir(A) if os.path.isfile(os.path.join(A, x, 'hasil.csv')))
for k in kode:
    a, fb = muat(os.path.join(A, k, 'hasil.csv')), os.path.join(B, k, 'hasil.csv')
    if not os.path.exists(fb): print(k, 'GAGAL: tidak ada hasil sesudah'); gagal += 1; continue
    b = muat(fb); salah = []; n = dict(berubah=0, pulih=0, baru=0)
    for c, v in a.items():
        if c not in b: salah.append(('hilang', c, v)); continue
        w = b[c]
        if w == v: continue
        if w == 'GALAT': salah.append(('menjadi GALAT', c, v)); continue
        if v == 'GALAT':
            al = aturan_c(k, c, w, b)
            if al: n['pulih'] += 1; daftar.append([k, *c, v, w, al]); continue
            salah.append(('GALAT kini bernilai di luar butir C', c, w)); continue
        alasan = next((r for r in (f(k, c, v, w, a, b) for f in ATURAN) if r), None)
        if alasan: n['berubah'] += 1; daftar.append([k, *c, v, w, alasan]); continue
        salah.append(('berubah', c, v, w))
    baru = [c for c in b if c not in a]
    for c in baru:
        m = SEL_BARU_B.match(c[0])
        if m and b[c] == NETRAL_B[m.group(2)]: n['baru'] += 1; continue
        salah.append(('sel baru', c, b[c]))
    st = 'ok' if not salah else 'GAGAL'
    gagal += st != 'ok'
    for x in n: tot[x] += n[x]
    if st != 'ok' or n['berubah'] or n['pulih'] or n['baru']:
        print(k, st, ' '.join(f'{x}={y}' for x, y in n.items()) + (f' | {salah[:4]}' if salah else ''))
print('JUMLAH:', ' '.join(f'{x}={y}' for x, y in tot.items()), f'| paket gagal {gagal} dari {len(kode)}')
if OUT:
    with open(OUT, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['paket', 'id', 'indeks', 'periode', 'nilai_lama', 'nilai_baru', 'sebab']); w.writerows(daftar)
sys.exit(1 if gagal else 0)
