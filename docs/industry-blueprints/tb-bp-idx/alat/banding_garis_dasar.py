"""Banding hasil.csv mesin per paket terhadap garis dasar (bukti netral penjaga pembagi).
Pakai: python3 -I banding_garis_dasar.py <folder garis dasar> <folder sesudah>
Tiap subfolder <KODE> berisi hasil.csv. Sel = (id, indeks, periode).
Gagal bila: sel garis dasar yang bukan GALAT berubah nilainya (teks persis), hilang, atau menjadi GALAT; atau ada sel baru.
Dicetak per paket: jumlah sel, GALAT sebelum, GALAT sesudah, GALAT yang kini bernilai."""
import csv, os, sys

A, B = sys.argv[1], sys.argv[2]


def muat(f):
    return {(r['id'], r['indeks'], r['periode']): r['nilai'] for r in csv.DictReader(open(f, encoding='utf-8'))}


gagal, tot = 0, [0, 0, 0]
for k in sorted(d for d in os.listdir(A) if os.path.isfile(os.path.join(A, d, 'hasil.csv'))):
    a, fb = muat(os.path.join(A, k, 'hasil.csv')), os.path.join(B, k, 'hasil.csv')
    if not os.path.exists(fb): print(k, 'GAGAL: tidak ada hasil sesudah'); gagal += 1; continue
    b = muat(fb)
    salah = [c for c, v in a.items() if v != 'GALAT' and b.get(c) != v]
    baru = [c for c in b if c not in a]
    ga, gb = sum(v == 'GALAT' for v in a.values()), sum(v == 'GALAT' for v in b.values())
    pulih = sum(1 for c, v in a.items() if v == 'GALAT' and b.get(c) not in (None, 'GALAT'))
    st = 'ok' if not salah and not baru else 'GAGAL'
    gagal += st != 'ok'
    tot[0] += ga; tot[1] += gb; tot[2] += pulih
    print(f'{k} {st} sel={len(a)} galat_sebelum={ga} galat_sesudah={gb} galat_kini_bernilai={pulih}'
          + (f' berubah={len(salah)} contoh={salah[:3]}' if salah else '') + (f' sel_baru={len(baru)}' if baru else ''))
print(f'JUMLAH: galat sebelum {tot[0]}, sesudah {tot[1]}, kini bernilai {tot[2]}; paket gagal {gagal}')
sys.exit(1 if gagal else 0)
