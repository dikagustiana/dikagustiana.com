"""Blok overhead yang mengikuti kegiatan (idempoten; tanpa angka bisnis; netral bila tidak diisi).

Sebelum blok ini, pool overhead tunai adalah jumlah tetap per bulan dan porsi variabelnya hanya klasifikasi, sehingga
biaya pool tidak ikut naik saat kegiatan naik. Blok ini memberi tiap pool tunai bersifat SEMI sebuah tarif per satuan
basis alokasinya (jam orang, jam mesin, atau volume keluaran, menurut kolom basis_alokasi pool itu). Pool berbasis luas
tidak diberi tarif karena luas bukan ukuran kegiatan:
  - POOL_X_POKOK  bagian dasar: rumus lama, tetap masuk nilai pool, porsi variabel, faktor serap, dan menganggur;
  - POOL_X_GERAK  bagian mengikuti kegiatan: tarif kali jumlah basis, diindeks sama seperti bagian dasar;
  - POOL_X        jumlah keduanya (id lama, dibaca pool tunai dan lapis khusus); akun pindah ke dua baris di atas;
  - OVH_GERAK     bagian mengikuti kegiatan ditelusuri ke objek biaya menurut basis pool asalnya, tanpa faktor serap,
                  lalu masuk overhead per objek biaya dan bagian variabelnya;
  - CEK alokasi   menambah bagian mengikuti kegiatan di sisi pool.
Berlaku di semua engine yang punya pool tunai SEMI berbasis kegiatan. E9 tidak punya blok pool. E11 hanya punya pool SEMI
berbasis luas, dan seluruh overhead-nya dikapitalisasi ke persediaan, jadi tidak diberi blok ini. Bila tarif kosong, semua baris baru bernilai kosong atau
nol dan hasil hitung sama dengan sebelum blok ini ada.
Pakai: python3 -I tambal_gerak.py <folder bp>. Dijalankan sesudah tambal_kapasitas.py."""
import csv, glob, os, re, sys

BP = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kerja/bp'
BASIS = ['JAM_ORANG', 'JAM_MESIN', 'VOL_OUTPUT', 'LUAS']
REF = re.compile(r'L[123](?:\.[A-Z0-9_]+)+')
# pemakai nilai pool dan porsi variabel yang sudah ditinjau; pemakai baru menghentikan skrip supaya ditinjau dulu
KODE_DIKENAL = {'POOL_VAR', 'POOL_TETAP', 'ALOKASI', 'CEK_ALOKASI', 'HPP_VAR_RASIO', 'CEK_ALOKASI_E2', 'CEK_ALOKASI_E3'}
TAMBAH_TOTAL = [  # (berkas, id, teks lama, teks baru): pemakai di luar pola umum yang harus ikut memuat bagian mengikuti kegiatan
 ('registry-L2-E4.csv', 'L2.E4.HPP_VAR_RASIO', 'JUMLAH_g(L2.E4.POOL_VAR[g])', 'JUMLAH_g(L2.E4.POOL_VAR[g]) + L2.E4.POOL_GERAK_TOTAL'),
 ('registry-L3-PRD-04.csv', 'L3.PRD04.CEK_ALOKASI_E2', 'JUMLAH_g(L2.E2.POOL_NILAI[g])', 'JUMLAH_g(L2.E2.POOL_NILAI[g]) + L2.E2.POOL_GERAK_TOTAL'),
 ('registry-L3-PRD-04.csv', 'L3.PRD04.CEK_ALOKASI_E3', 'JUMLAH_g(L2.E3.POOL_NILAI[g])', 'JUMLAH_g(L2.E3.POOL_NILAI[g]) + L2.E3.POOL_GERAK_TOTAL'),
]


def baca(f):
    rd = csv.DictReader(open(f, encoding='utf-8')); return rd.fieldnames, list(rd)


def tulis(f, kol, rows):
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=kol); w.writeheader(); w.writerows(rows)


def ganti_sekali(r, lama, baru):
    if baru in r['rumus']: return
    if r['rumus'].count(lama) != 1: raise SystemExit(f'{r["id"]}: teks yang hendak diganti tidak ditemukan tepat sekali: {lama}')
    r['rumus'] = r['rumus'].replace(lama, baru)


def tambal(e):
    E = f'L2.{e}'; f = os.path.join(BP, f'registry-L2-{e}.csv'); kol, rows = baca(f)
    byid = {r['id']: r for r in rows}
    if f'{E}.POOL_NILAI' not in byid: print(e, 'tanpa blok pool, dilewati'); return []
    sudah = f'{E}.POOL_GERAK_TOTAL' in byid
    drv = [r for r in rows if 'PILIH_BASIS(' in r['rumus']]
    assert len(drv) == 1, (e, [r['id'] for r in drv])
    arg = [a.strip() for a in re.fullmatch(r'PILIH_BASIS\((.*)\)', drv[0]['rumus']).group(1).split(', ')]
    assert len(arg) == 5 and arg[0] == f'{E}.POOL_NILAI[g]', (e, arg)
    dd = [x for x in drv[0]['dimensi'].split(',') if x != 'g']; assert len(dd) == 1, (e, drv[0]['dimensi'])
    d = dd[0]
    basis_arg = dict(zip(BASIS, arg[1:]))
    for a in basis_arg.values(): assert a.endswith(f'[{d}]') and byid[a.split('[')[0]]['dimensi'] == d, (e, a)
    ovh = [r for r in rows if r['rumus'].startswith(f'JUMLAH_g({E}.ALOKASI[g,{d}])')]
    ovh_var = [r for r in rows if r['rumus'].startswith(f'JUMLAH_g({E}.POOL_VAR[g] * {drv[0]["id"]}[g,{d}] / ')]
    assert len(ovh) == 1 and len(ovh_var) <= 1, (e, [r['id'] for r in ovh + ovh_var])
    # pemakai nilai pool dan porsi variabel harus sudah ditinjau
    for b in sorted(glob.glob(os.path.join(BP, 'registry-*.csv'))):
        for r in baca(b)[1]:
            if {f'{E}.POOL_NILAI', f'{E}.POOL_VAR'} & set(REF.findall(r['rumus'])):
                k = r['id'].split('.', 2)[2]
                if not (k in KODE_DIKENAL or r['id'] in (drv[0]['id'], ovh[0]['id']) or (ovh_var and r['id'] == ovh_var[0]['id'])):
                    raise SystemExit(f'{r["id"]}: pemakai nilai pool atau porsi variabel yang belum ditinjau untuk bagian mengikuti kegiatan')
    pool = [r['id'][len(E) + 6:-6] for r in rows if re.fullmatch(re.escape(E) + r'\.POOL_[A-Z_]+_DASAR', r['id'])
            and r['tipe'] == 'ASUMSI' and byid[r['id'][:-6]]['sifat'] == 'SEMI' and byid[r['id'][:-6]]['basis_alokasi'] != 'LUAS']
    if not pool: print(e, 'tanpa pool tunai SEMI berbasis kegiatan, dilewati'); return []
    if sudah:
        for x in pool: assert {f'{E}.POOL_{x}_TARIF', f'{E}.POOL_{x}_POKOK', f'{E}.POOL_{x}_GERAK'} <= set(byid), (e, x)
        print(e, 'sudah bertambal, dilewati'); return pool
    sisip = {}          # id jangkar -> baris yang disisipkan sesudahnya

    def baru(**k):
        r = {c: '' for c in kol}; r.update(lapis='2', dimensi='-', **k); return r
    for x in pool:
        P = f'{E}.POOL_{x}'; r = byid[P]; das = byid[P + '_DASAR']; b = r['basis_alokasi']; a = basis_arg[b]
        assert r['tipe'] == 'RUMUS' and r['arus_saldo'] == 'ARUS' and r['akun_penampung'] and r['dimensi'] == '-', P
        assert r['rumus'].startswith(P + '_DASAR * '), (P, r['rumus'])
        ekor = r['rumus'][len(P + '_DASAR'):]
        sat = 'Rp/' + byid[a.split('[')[0]]['satuan']
        tarif = baru(id=P + '_TARIF', bagian=das['bagian'], label_id=r['label_id'] + ', tarif per satuan basis', label_en=r['label_en'] + ' rate per basis unit',
                     satuan=sat, tipe='ASUMSI', arus_saldo='TARIF', sifat='VAR', basis_alokasi=b, langkah=das['langkah'],
                     catatan='Kosong berarti pool ini tidak mengikuti kegiatan dan blok ini netral; diisi pada harga awal per satuan basis alokasinya')
        pokok = dict(r, id=P + '_POKOK', label_id=r['label_id'] + ', bagian dasar', label_en=r['label_en'] + ' base portion', catatan='Jumlah per bulan yang tidak mengikuti kegiatan')
        gerak = dict(r, id=P + '_GERAK', label_id=r['label_id'] + ', bagian mengikuti kegiatan', label_en=r['label_en'] + ' activity-driven portion', sifat='VAR',
                     rumus=f'{P}_TARIF * JUMLAH_{d}({a})' + ekor, catatan='Tarif kali jumlah basis alokasi pool ini, diindeks seperti bagian dasar')
        r.update(rumus=f'{P}_POKOK + {P}_GERAK', arus_saldo='SUBTOTAL', akun_penampung='', catatan='Bagian dasar ditambah bagian mengikuti kegiatan; akun ada di kedua bagiannya')
        sisip[P + '_DASAR'] = [tarif, pokok, gerak]
        nil = byid[f'{E}.POOL_NILAI']; n0 = nil['rumus']
        nil['rumus'] = re.sub(re.escape(P) + r'(?![A-Z_])', P + '_POKOK', n0)
        assert nil['rumus'] != n0 and nil['rumus'].count(P + '_POKOK') == 1, P
    nil = byid[f'{E}.POOL_NILAI']
    nil['catatan'] = (nil['catatan'] + '; ' if nil['catatan'] else '') + 'hanya bagian dasar, bagian mengikuti kegiatan ditelusuri langsung ke objek biaya'
    tun = byid[f'{E}.POOL_TUNAI']
    for x in pool: assert re.search(re.escape(f'{E}.POOL_{x}') + r'(?![A-Z_])', tun['rumus']), (e, x)
    sisip[tun['id']] = [baru(id=f'{E}.POOL_GERAK_TOTAL', bagian=tun['bagian'], label_id='Overhead mengikuti kegiatan', label_en='Activity-driven overhead', satuan='Rp',
                             tipe='RUMUS', arus_saldo='SUBTOTAL', rumus=' + '.join(f'{E}.POOL_{x}_GERAK' for x in pool), fsli=tun['fsli'],
                             catatan='Jumlah bagian mengikuti kegiatan semua pool; sudah termasuk di pool tunai')]
    lacak = ' + '.join(f'JIKA(JUMLAH_{d}({basis_arg[byid[f"{E}.POOL_{x}"]["basis_alokasi"]]}), {E}.POOL_{x}_GERAK * {basis_arg[byid[f"{E}.POOL_{x}"]["basis_alokasi"]]}'
                       f' / JUMLAH_{d}({basis_arg[byid[f"{E}.POOL_{x}"]["basis_alokasi"]]}), L1.0.NOL)' for x in pool)
    og = baru(id=f'{E}.OVH_GERAK', bagian=ovh[0]['bagian'], label_id='Overhead mengikuti kegiatan per objek biaya', label_en='Activity-driven overhead by cost object',
              satuan='Rp', tipe='RUMUS', arus_saldo='SUBTOTAL', rumus=lacak, fsli=ovh[0]['fsli'],
              catatan='Ditelusuri menurut basis alokasi pool asalnya, tanpa faktor serap; jumlahnya sama dengan bagian mengikuti kegiatan')
    og['dimensi'] = d
    sisip[f'{E}.CEK_ALOKASI'] = [og]
    for r in ovh + ovh_var: r['rumus'] += f' + {E}.OVH_GERAK[{d}]'
    ganti_sekali(byid[f'{E}.CEK_ALOKASI'], f'JUMLAH_g({E}.POOL_NILAI[g])', f'JUMLAH_g({E}.POOL_NILAI[g]) + {E}.POOL_GERAK_TOTAL')
    out = []
    for r in rows:
        out.append(r); out += sisip.pop(r['id'], [])
    assert not sisip and len({r['id'] for r in out}) == len(out) == len(rows) + 3 * len(pool) + 2, e
    tulis(f, kol, out)
    print(e, 'pool bertarif', len(pool), pool, '| basis per', d)
    return pool


ada = sorted(int(os.path.basename(f)[13:-4]) for f in glob.glob(os.path.join(BP, 'registry-L2-E*.csv')))
for n in ada: tambal(f'E{n}')
for b, i, lama, baru_ in TAMBAH_TOTAL:
    f = os.path.join(BP, b)
    if not os.path.exists(f): continue
    kol, rows = baca(f)
    for r in rows:
        if r['id'] == i: ganti_sekali(r, lama, baru_); break
    else: raise SystemExit(f'{i} tidak ada di {b}')
    tulis(f, kol, rows)
