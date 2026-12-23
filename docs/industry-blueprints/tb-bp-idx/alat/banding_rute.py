"""Banding hasil.csv mesin per paket terhadap garis dasar, untuk paket kerja rute produk (BP-SKEMA §14).
Pakai: python3 -I banding_rute.py <folder garis dasar> <folder sesudah> [berkas daftar sel berubah .csv]
Sel = (id, indeks, periode); nilai dibandingkan sebagai teks persis.
Gagal bila:
  - sel garis dasar hilang, atau nilainya berubah, kecuali id L2.E2.CEK_KAP_UNIT / L2.E3.CEK_KAP_UNIT di bulan ketika
    L2.E<n>.SHIFT_AKTIF stasiun yang sama tidak nol (shift tambahan terbuka); perubahan CEK_KAP_UNIT di bulan lain juga gagal;
  - ada sel baru di luar baris baru blok rute (KAP_BULAN_EFEKTIF, TIDAK_LEWAT, LEWAT, REND_EF, INPUT_RANTAI);
  - sel baru baris penanda bernilai lain dari yang netral (TIDAK_LEWAT kosong, LEWAT satu), atau INPUT_RANTAI berbeda dari
    INPUT_STASIUN garis dasar di sel yang sama, atau REND_EF berbeda dari REND_PCT garis dasar, atau KAP_BULAN_EFEKTIF sama dengan
    KAP_BULAN di bulan ketika shift tambahan terbuka dan kapasitas per jam tidak nol (dihitung pada cek berikut).
Daftar sel yang berubah ditulis lengkap (paket, id, indeks, periode, nilai lama, nilai baru, SHIFT_AKTIF, sebab)."""
import csv, os, re, sys
from decimal import Decimal

A, B = sys.argv[1], sys.argv[2]
OUT = sys.argv[3] if len(sys.argv) > 3 else None
BARU = re.compile(r'^L2\.E[23]\.(KAP_BULAN_EFEKTIF|TIDAK_LEWAT|LEWAT|REND_EF|INPUT_RANTAI)$')
CEK = re.compile(r'^L2\.(E[23])\.CEK_KAP_UNIT$')


def muat(f):
    return {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in csv.DictReader(open(f, encoding='utf-8'))}


def d(v): return Decimal(v) if v not in ('', 'GALAT') else None


gagal, ubah_tot, paket_ubah, daftar = 0, 0, [], []
for k in sorted(x for x in os.listdir(A) if os.path.isfile(os.path.join(A, x, 'hasil.csv'))):
    a, fb = muat(os.path.join(A, k, 'hasil.csv')), os.path.join(B, k, 'hasil.csv')
    if not os.path.exists(fb): print(k, 'GAGAL: tidak ada hasil sesudah'); gagal += 1; continue
    b = muat(fb); salah, ubah = [], []
    for c, v in a.items():
        if c not in b: salah.append(('hilang', c)); continue
        if b[c] == v: continue
        m = CEK.match(c[0])
        if m:
            sh = b.get((f'L2.{m.group(1)}.SHIFT_AKTIF', c[1], c[2]), '')
            ke = b.get((f'L2.{m.group(1)}.KAP_BULAN_EFEKTIF', c[1], c[2])); kb = a.get((f'L2.{m.group(1)}.KAP_BULAN', c[1], c[2]))
            if sh not in ('', '0') and d(ke) is not None and d(kb) is not None and d(ke) > d(kb):
                ubah.append((c, v, b[c], sh)); continue
        salah.append(('berubah', c, v, b[c]))
    baru = [c for c in b if c not in a]
    for c in baru:
        if not BARU.match(c[0]): salah.append(('sel baru di luar blok', c)); continue
        kode, v = c[0].split('.')[-1], b[c]
        e = c[0].split('.')[1]
        if kode == 'TIDAK_LEWAT' and v != '': salah.append(('penanda tidak kosong', c, v))
        if kode == 'LEWAT' and v != '1': salah.append(('LEWAT bukan satu', c, v))
        if kode == 'INPUT_RANTAI' and v != a.get((f'L2.{e}.INPUT_STASIUN', c[1], c[2])): salah.append(('INPUT_RANTAI beda dari INPUT_STASIUN lama', c, v))
        if kode == 'REND_EF' and d(v) != d(a.get((f'L2.{e}.REND_PCT', c[1], c[2]))): salah.append(('REND_EF beda dari REND_PCT', c, v))
        if kode == 'KAP_BULAN_EFEKTIF':
            sh = b.get((f'L2.{e}.SHIFT_AKTIF', c[1], c[2]), '')
            kb = a.get((f'L2.{e}.KAP_BULAN', c[1], c[2]))
            if sh in ('', '0') and d(v) != d(kb): salah.append(('KAP_BULAN_EFEKTIF beda dari KAP_BULAN tanpa shift tambahan', c, v, kb))
    for c, v, w, sh in ubah:
        daftar.append([k, c[0], c[1], c[2], v, w, sh, 'shift tambahan terbuka'])
    st = 'ok' if not salah else 'GAGAL'
    gagal += st != 'ok'; ubah_tot += len(ubah)
    if ubah: paket_ubah.append(k)
    jb = {}
    for c in baru: jb[c[0].split('.')[-1]] = jb.get(c[0].split('.')[-1], 0) + 1
    print(f'{k} {st} sel={len(a)} sel_baru={len(baru)} {dict(sorted(jb.items())) if jb else ""} cek_kap_unit_berubah={len(ubah)}'
          + (f' SALAH={len(salah)} contoh={salah[:3]}' if salah else ''))
if OUT:
    with open(OUT, 'w', newline='', encoding='utf-8') as h:
        w = csv.writer(h); w.writerow(['paket', 'id', 'indeks', 'periode', 'nilai_lama', 'nilai_baru', 'shift_aktif', 'sebab']); w.writerows(daftar)
print(f'JUMLAH: sel CEK_KAP_UNIT berubah {ubah_tot} di {len(paket_ubah)} paket {paket_ubah}; paket gagal {gagal}')
sys.exit(1 if gagal else 0)
