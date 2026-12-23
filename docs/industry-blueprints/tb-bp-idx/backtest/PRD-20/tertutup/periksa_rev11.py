"""Pemeriksaan revisi 11 PRD-20 (penulis kebijakan). Mesin tidak dijalankan; hanya membaca keluaran yang sudah ada.
(a) semua sel lama sama antara keluaran sebelum (/tmp/dasar11) dan sesudah (/tmp/s7/f) revisi;
(b) akun TB yang baru dihitung dari komponennya menurut kalimat bagian O KEBIJAKAN, lalu dicocokkan dengan tb_akhir.csv;
(c) hubungan kontrol TB di bagian O."""
import csv, sys
K = 'PRD-20'; ENG = ['E3', 'E2']; TAMBAH_TB = {}
P = ['2027-01', '2027-02', '2027-03']; BATAS = 1e-6
A, C = (sys.argv[1:3] if len(sys.argv) > 2 else (f'/tmp/dasar11/{K}', f'/tmp/s7/f/{K}'))
D = f'/home/claude/backtest/{K}/'
def baca(f, kol): return {tuple(r[k] for k in kol): r['nilai'] for r in csv.DictReader(open(f, encoding='utf-8'))}
def sama(a, b):
    try: x, y = float(a), float(b)
    except ValueError: return a == b
    return abs(x - y) <= max(BATAS, 1e-13 * abs(x))
gagal = 0
def lapor(ok, teks):
    global gagal
    gagal += not ok; print('OK   ' if ok else 'GAGAL', teks)
# (a)
for f, kol in (('hasil.csv', ('id', 'indeks', 'periode')), ('tb_akhir.csv', ('akun', 'periode'))):
    a, b = baca(f'{A}/{f}', kol), baca(f'{C}/{f}', kol)
    beda = [k for k in a if k not in b or not sama(a[k], b[k])]
    lapor(not beda, f'{f}: {len(a) - len(beda)} dari {len(a)} sel lama sama; {len(set(b) - set(a))} sel baru; beda {beda[:5]}')
    print('      id atau akun baru:', sorted({k[0] for k in set(b) - set(a)}))
H = {}
for (i, x, p), v in baca(f'{C}/hasil.csv', ('id', 'indeks', 'periode')).items():
    try: H.setdefault((i, p), {})[x] = float(v)
    except ValueError: pass
TB = {k: float(v) for k, v in baca(f'{C}/tb_akhir.csv', ('akun', 'periode')).items()}
J = {r['kunci']: r['jenis'] for r in csv.DictReader(open(D + 'AKUN-TB.csv', encoding='utf-8'))}
def bln(i, p, saring=''):
    d = H.get((i, p))
    assert d is not None, i
    return sum(v for x, v in d.items() if saring in x)
def kum(i, t, saring=''): return sum(bln(i, p, saring) for p in P[:t + 1])
def cocok(nama, t, hit, mesin): lapor(abs(hit - mesin) < 0.01, f'{nama} {P[t]}: hitung {hit:,.3f} mesin {mesin:,.3f}')
isian = {r['id'] for r in csv.DictReader(open(D + 'masukan/isian.csv', encoding='utf-8')) if r['nilai'] not in ('', '0')}
OVH = ['OVH_LISTRIK', 'OVH_AIR', 'OVH_PEML_MESIN', 'OVH_PEML_BANG', 'OVH_RT_PABRIK', 'OVH_MUTU', 'OVH_ASURANSI_PABRIK']
for t, p in enumerate(P):
    # (b) biaya konversi diserap = upah langsung + energi proses + overhead per produk, kredit, kumulatif
    ds = -sum(kum(f'L2.{e}.{i}', t) for e in ENG for i in ('UPAH_PRODUK', 'ENERGI', 'OVH_PRODUK'))
    cocok('BIAYA_DISERAP', t, ds, TB['BIAYA_DISERAP', p])
    lapor('L2.E2.PORSI_KAPITAL' not in isian and TB['KAPITALISASI_BIAYA', p] == 0, f'KAPITALISASI_BIAYA {p}: nol, porsi kapitalisasi kosong')
    if 'E3' in ENG:
        lapor(not any('HAK_BAHAN' in i for i in isian) and TB['K3_HAK_BAHAN', p] == 0 == TB['K3_BEBAN_HAK_BAHAN', p], f'K3_HAK_BAHAN dan K3_BEBAN_HAK_BAHAN {p}: nol, isian kosong')
    for nama, bagian in TAMBAH_TB.items():
        cocok(nama, t, sum(s * kum(i, t, sar) for i, s, sar in bagian), TB[nama, p])
    # (c)
    ner = sum(v for (a, q), v in TB.items() if q == p and J[a] in ('aset', 'liabilitas', 'ekuitas'))
    lr = sum(v for (a, q), v in TB.items() if q == p and J[a] in ('beban', 'pendapatan'))
    cocok('jumlah akun neraca = 0', t, 0.0, ner)
    cocok('jumlah akun laba rugi = -laba bersih kumulatif + IDLE', t, -kum('L1.15.LABA_BERSIH', t) + TB['IDLE', p], lr)
    sdm = sum(v for q in P[:t + 1] for x, v in H['L1.9.BIAYA_SDM', q].items() if x.split('=')[1] in ('LANGSUNG', 'TIDAK_LANGSUNG', 'STAF_PABRIK'))
    peny = sum(sum(bln(f'L2.{e}.POOL_PENY', q) for e in ENG) for q in P[:t + 1])
    cocok('besar BIAYA_DISERAP = SDM pabrik + penyusutan pabrik + OVH_ + ENERGI - IDLE', t, sdm + peny + sum(TB[o, p] for o in OVH) + TB['ENERGI', p] - TB['IDLE', p], -TB['BIAYA_DISERAP', p])
    if ENG == ['E2']:
        awal = {}
        for r in csv.DictReader(open(D + 'masukan/saldo_awal.csv', encoding='utf-8')):
            awal[r['id']] = awal.get(r['id'], 0.0) + float(r['nilai'])
        naik = sum(bln(i, p) - awal.get(i, 0.0) for i in ('L2.E2.SALDO_WIP', 'L2.E2.SALDO_JADI'))
        cocok('HPP + AFKIR = bahan + biaya konversi diserap - kenaikan barang dalam proses dan barang jadi', t, kum('L2.E2.BIAYA_BAHAN', t) - TB['BIAYA_DISERAP', p] - naik, TB['HPP', p] + TB['AFKIR', p])
print('SEMUA COCOK' if not gagal else f'{gagal} GAGAL')
