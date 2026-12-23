"""Uji blok overhead yang mengikuti kegiatan di SEMUA engine dengan isian acak berdimensi (bukan kunci hitung tangan).
Per paket dan per engine yang punya blok: tarif diisi acak oleh rancangan uji neraca, lalu diperiksa per bulan
  1. bagian mengikuti kegiatan tiap pool = tarif isian x jumlah basis pool x indeks harga (x skenario energi bila bagian
     dasarnya memakainya), dihitung ulang di sini dari nilai isian dan baris basis, bukan dari rumus blok;
  2. jumlah per objek biaya = jumlah semua pool (penelusuran habis);
  3. nilai pool anggota bertarif = bagian dasarnya saja;
  4. CEK alokasi engine nol, kecuali di bulan yang alokasi pool-nya kena pembagi nol (jumlah driver nol; cacat lama);
  5. neraca seimbang.
Engine yang jumlah basisnya nol di semua bulan dilaporkan TIDAK AKTIF, bukan lulus.
Pakai: python3 -I uji_gerak_engine.py [kode paket ...] [--benih N] [--akar folder paket]"""
import csv, glob, os, re, sys
from decimal import Decimal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hitung as H
import uji_neraca_dim as U

BASIS = ['JAM_ORANG', 'JAM_MESIN', 'VOL_OUTPUT', 'LUAS']
arg = sys.argv[1:]
benih = int(arg[arg.index('--benih') + 1]) if '--benih' in arg else 1
if '--akar' in arg: U.AKAR = arg[arg.index('--akar') + 1]; arg = [a for a in arg if a != U.AKAR]
kode = [a for a in arg if not a.startswith('--') and not a.isdigit()] or sorted(os.path.basename(d) for d in glob.glob(U.AKAR + '/*'))
D = lambda v: H.angka(v)


def dekat(a, b, skala):
    return abs(a - b) <= max(Decimal('0.001'), Decimal('1e-20') * max(abs(a), abs(b), skala))


ringkas, gagal, per_engine, lewat = [], 0, {}, 0
for k in kode:
    P = H.Paket(os.path.join(U.AKAR, k))
    eng = sorted({i.split('.')[1] for i in P.rows if re.fullmatch(r'L2\.E\d+\.POOL_GERAK_TOTAL', i)}, key=lambda e: int(e[1:]))
    if not eng: ringkas.append((k, '-', 'TANPA BLOK', '')); continue
    M, _ = U.bangun_masukan(P, benih)
    m = H.Mesin(P, M, bagi_nol='nol')
    try: ner = [D(m.nilai('L1.15.CEK_NERACA', (), t)) for t in range(m.T)]
    except H.Bergantung: ringkas.append((k, ','.join(eng), 'GALAT', 'neraca tidak terhitung')); continue
    skala_n = max(abs(D(m.nilai('L1.15.TOTAL_ASET', (), t))) for t in range(m.T))
    for e in eng:
        E = f'L2.{e}'; salah = []; aktif = False
        drv = [i for i in P.rows if i.startswith(E + '.') and 'PILIH_BASIS(' in P.rows[i]['rumus']][0]
        ba = dict(zip(BASIS, [a.strip().split('[')[0] for a in re.fullmatch(r'PILIH_BASIS\((.*)\)', P.rows[drv]['rumus']).group(1).split(', ')][1:]))
        d = [x for x in P.dims[drv] if x != 'g'][0]
        pool = [i[:-6] for i in P.rows if re.fullmatch(re.escape(E) + r'\.POOL_[A-Z_]+_TARIF', i)]
        ovh = [i for i in P.rows if i.startswith(E + '.') and P.rows[i]['rumus'].startswith(f'JUMLAH_g({E}.ALOKASI[g,{d}])')][0]
        susun = [a[1] for a in P.susun[(e, 'g')][1]]; ang_g = m.anggota(e, 'g')
        for t in range(m.T):
            per = M.periode[t][0]; idx = D(m.nilai('L1.1.IDX_INFL', (), t)); sken = D(m.nilai('L1.17.SKEN_ENERGI', (), t))
            tot = Decimal(0)
            for p in pool:
                tarif = M.isian.get((p + '_TARIF', frozenset(), per), M.isian.get((p + '_TARIF', frozenset(), '*')))
                tarif = D(tarif) if tarif is not None else Decimal(0)
                brow = ba[P.rows[p]['basis_alokasi']]
                jb = sum(D(m.nilai(brow, x, t)) for x in m.sel_semua(brow))
                harap = tarif * jb * idx * ((1 + sken) if 'L1.17.SKEN_ENERGI' in P.rows[p + '_POKOK']['rumus'] else 1)
                dapat = D(m.nilai(p + '_GERAK', (), t)); tot += harap
                if not dekat(dapat, harap, skala_n): salah.append(f'{p}_GERAK {per}: {dapat} lawan {harap}')
                g = ang_g[susun.index(p + '_POKOK')]
                if D(m.nilai(E + '.POOL_NILAI', (g,), t)) != D(m.nilai(p + '_POKOK', (), t)): salah.append(f'{p}: nilai pool bukan bagian dasar {per}')
                if D(m.nilai(p, (), t)) != D(m.nilai(p + '_POKOK', (), t)) + dapat: salah.append(f'{p}: jumlah pool {per}')
            if tot != 0: aktif = True
            lacak = sum(D(m.nilai(E + '.OVH_GERAK', x, t)) for x in m.sel_semua(E + '.OVH_GERAK'))
            if not dekat(lacak, tot, skala_n): salah.append(f'penelusuran {per}: {lacak} lawan {tot}')
            ca = D(m.nilai(E + '.CEK_ALOKASI', (), t))
            # bulan dengan pembagi nol di alokasi pool (jumlah driver nol, cacat lama yang sudah tercatat) tidak dinilai
            if (E + '.ALOKASI', per) in {(g[1], g[3]) for g in m.galat if g[0] == 'bagi-nol'}: lewat += 1
            elif not dekat(ca, Decimal(0), skala_n): salah.append(f'CEK_ALOKASI {per}: {ca}')
            if not dekat(ner[t], Decimal(0), skala_n): salah.append(f'CEK_NERACA {per}: {ner[t]}')
        st = 'GAGAL' if salah else 'LULUS' if aktif else 'TIDAK AKTIF'; gagal += bool(salah)
        per_engine.setdefault(e, [0, 0, 0]); per_engine[e][{'LULUS': 0, 'GAGAL': 1, 'TIDAK AKTIF': 2}[st]] += 1
        ringkas.append((k, e, st, '; '.join(salah[:3])))
for r in ringkas:
    if r[2] != 'LULUS': print(*r)
print('per engine (lulus, gagal, tidak aktif):', {e: tuple(v) for e, v in sorted(per_engine.items(), key=lambda z: int(z[0][1:]))})
print(f'UJI GERAK ENGINE benih {benih}: {sum(1 for r in ringkas if r[2] == "LULUS")} lulus, {gagal} gagal, '
      f'{sum(1 for r in ringkas if r[2] == "TIDAK AKTIF")} tidak aktif (jumlah basis nol), {sum(1 for r in ringkas if r[2] == "GALAT")} galat, '
      f'{sum(1 for r in ringkas if r[2] == "TANPA BLOK")} paket tanpa blok; {lewat} bulan cek alokasi tidak dinilai karena pembagi nol lama')
sys.exit(1 if gagal else 0)
