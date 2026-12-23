"""Perpanjang masukan PRD-03 dari 3 ke 12 bulan. Apr-Des asumsi rekaan."""
import csv, os, shutil, calendar, sys
SRC, DST = sys.argv[1], sys.argv[2]
os.makedirs(DST, exist_ok=True)
for f in ('anggota.csv', 'saldo_awal.csv', 'tb_awal.csv'): shutil.copy(f'{SRC}/{f}', DST)
B = [f'2027-{m:02d}' for m in range(1, 13)]
with open(f'{DST}/periode.csv', 'w', newline='') as h:
    w = csv.writer(h); w.writerow(['periode', 'hari_kalender', 'status'])
    for m, b in enumerate(B, 1): w.writerow([b, calendar.monthrange(2027, m)[1], 'BP'])
IDX = dict(zip(B[3:], [1.0, 1.0, 1.05, 1.05, 1.0, 1.0, 1.05, 1.05, 1.10]))
LIBUR = dict(zip(B[3:], [5, 7, 5, 5, 6, 4, 5, 4, 5]))
TETAP = {'L1.1.INFLASI', 'L1.9.IMBALAN_KERJA', 'L1.8.LISTING', 'L1.12.BAYAR_SEWA', 'L1.12.ANGSURAN',
         'L1.13.KOREKSI', 'L1.13.PPH25', 'L1.15.PDPT_BUNGA', 'L2.E2.HARGA_LOKAL'}
rows = list(csv.DictReader(open(f'{SRC}/isian.csv', encoding='utf-8')))
tambah = []
for r in rows:
    i, p = r['id'], r['periode']
    if i == 'L2.E2.VOL_JUAL' and p == '2027-01':
        tambah += [dict(r, periode=b, nilai=str(round(float(r['nilai']) * k))) for b, k in IDX.items()]
    if i in TETAP and p == '2027-03': tambah += [dict(r, periode=b) for b in B[3:]]
# ambang kapasitas: oven punya satu shift cadangan, biaya rekaan Rp30 juta per shift per bulan
tambah += [dict(id='L2.E2.SHIFT_CADANGAN', indeks='s=oven', periode='*', nilai='1'), dict(id='L2.E2.BIAYA_SHIFT_DASAR', indeks='s=oven', periode='*', nilai='30000000')]
# overhead mengikuti kegiatan: listrik, air, dan pemeliharaan mesin pabrik dipecah menjadi bagian dasar dan tarif per jam mesin
# (angka rekaan; kira-kira bagian variabel lama dibagi 380 jam mesin sebulan). Porsi variabel pool itu dikosongkan
# karena bagian yang bergerak kini dibawa tarif. Berlaku sepanjang tahun, jadi Jan-Mar tidak lagi sama dengan back test.
GERAK = {'LISTRIK': (8000000, 30000, 'listrik pabrik'), 'AIR': (2500000, 6500, 'air dan utilitas'), 'PEML_MESIN': (4800000, 8500, 'pemeliharaan mesin')}
buang = {f'L2.E2.POOL_{x}_DASAR' for x in GERAK} | {('L2.E2.POOL_VAR_PCT', 'g=' + g) for _, _, g in GERAK.values()}
n0 = len(rows); rows = [r for r in rows if r['id'] not in buang and (r['id'], r['indeks']) not in buang]; assert n0 - len(rows) == 6, n0 - len(rows)
for x, (dasar, tarif, g) in GERAK.items():
    tambah += [dict(id=f'L2.E2.POOL_{x}_DASAR', indeks='', periode='*', nilai=str(dasar)), dict(id=f'L2.E2.POOL_{x}_TARIF', indeks='', periode='*', nilai=str(tarif))]
tambah += [dict(id='L1.1.HARI_LIBUR', indeks='', periode=b, nilai=str(v)) for b, v in LIBUR.items()]
with open(f'{DST}/isian.csv', 'w', newline='', encoding='utf-8') as h:
    w = csv.DictWriter(h, ['id', 'indeks', 'periode', 'nilai']); w.writeheader(); w.writerows(rows + tambah)
print(len(rows), len(tambah))
