"""Uji struktur susunan_multi.gabung untuk semua kombinasi engine di 25 paket multi-engine (tanpa E10, E11 yang belum punya susunan),
dua kali: dasar = MM.spek(engine) seperti paket satu engine; penuh = MM.spek(engine, semua blok pilihan engine itu).
Bukan uji angka: memeriksa U.gabung lolos (sheet, blok, sisip, urutan) dan tiap id L1.90/L1.91 yang dirujuk rumus atau ditempatkan punya baris.
Pakai: python3 uji_struktur_multi.py"""
import glob, importlib, os, re, sys
import susunan_umum as U, susunan_umum_tambah as UT, susunan_multi as MM

PILIH = {}
for (e, b) in MM.PILIHAN: PILIH.setdefault(e, []).append(b)

def periksa(S):
    ada = set(S['BARIS'])
    for i, d in S['BARIS'].items():
        for r in re.findall(r'L1\.9[01]\.[A-Z0-9_]+', d.get('rumus', '')): assert r in ada, ('rujukan tanpa baris', i, r)
    tempat = [MM.idb(q) for _, bl in S['SHEET'] for _, ids in bl for q in ids]
    for i in tempat:
        if i.startswith(('L1.90.', 'L1.91.')): assert i in ada, ('tempat tanpa baris', i)
    dobel = {i for i in tempat if tempat.count(i) > 1 and not i.startswith(('AWAL:', 'L2.E'))}   # dobel di dalam satu engine sudah ada di paket satu engine (E6)
    assert not dobel, ('ditempatkan dua kali', sorted(dobel)[:5])
    return len(S['SHEET']), len(tempat)

kombi = set()
for d in glob.glob('/home/claude/kerja/paket/*'):
    e = sorted(int(os.path.basename(x)[13:-4]) for x in glob.glob(d + '/registry-L2-E*.csv'))
    if len(e) > 1 and not {10, 11} & set(e): kombi.add(tuple(e))
gagal = 0
for k in sorted(kombi):
    mods = [importlib.import_module(f'susunan_e{n}') for n in k]
    for mode in ('dasar', 'penuh'):
        try:
            mesin = [(m, f'L{n}', MM.spek(m, *(PILIH.get(f'E{n}', []) if mode == 'penuh' else ()))) for m, n in zip(mods, k)]
            S = MM.gabung(U, mesin, {}, UT=UT)
            print(k, mode, 'lolos: sheet %d, baris tertempat %d' % periksa(S))
        except Exception as ex:
            gagal += 1; print(k, mode, 'GAGAL', repr(ex)[:300])
# susunan paket tiga engine OPS-33 (E2 + E5 + E1, sejak paket kerja "OPS-33 bisa dihitung"): susunan nyata paket, bukan hanya kombinasi engine
nyata = 0
for kode in ('ops33',):
    try:
        print(kode, 'susunan paket lolos: sheet %d, baris tertempat %d' % periksa(vars(importlib.import_module(f'susunan_{kode}'))))
    except Exception as ex:
        gagal += 1; print(kode, 'susunan paket GAGAL', repr(ex)[:300])
    nyata += 1
print('STRUKTUR MULTI:', 2 * len(kombi) + nyata - gagal, 'lolos dari', 2 * len(kombi) + nyata, '| kombinasi', sorted(kombi), '| susunan paket', nyata)
sys.exit(1 if gagal else 0)
