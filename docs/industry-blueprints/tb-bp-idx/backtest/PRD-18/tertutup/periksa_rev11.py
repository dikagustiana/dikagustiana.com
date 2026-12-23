"""Pemeriksaan revisi 11 PRD-18 (penulis kebijakan). Mesin tidak dijalankan; hanya membaca keluaran yang sudah ada.
(a) semua sel lama sama antara keluaran sebelum (/tmp/dasar11) dan sesudah (/tmp/s7/f) revisi;
(b) akun TB yang baru dihitung dari komponennya menurut kalimat bagian O KEBIJAKAN, lalu dicocokkan dengan tb_akhir.csv;
(c) hubungan kontrol TB di bagian O."""
import csv, sys
K = 'PRD-18'; ENG = ['E2']; TAMBAH_TB = {
    'PENJUALAN': [('L2.E2.PDPT_KOTOR', -1, '')],
    'POTONGAN': [('L2.E2.DISKON', 1, '')],
    'KLAIM': [('L2.E2.KLAIM', 1, '')],
    'RETUR': [('L2.E2.RETUR', 1, '')],
    'PDPT_SAMPINGAN': [('L2.E2.PDPT_GRADE2', -1, '')],
    'HPP': [('L2.E2.HPP', 1, '')],
    'AFKIR': [('L2.E2.AFKIR', 1, '')],
    'IDLE': [('L2.E2.IDLE', 1, '')],
    'ENERGI': [('L2.E2.ENERGI', 1, '')],
    'OVH_LISTRIK': [('L2.E2.POOL_LISTRIK_POKOK', 1, ''), ('L2.E2.POOL_LISTRIK_GERAK', 1, '')],
    'OVH_AIR': [('L2.E2.POOL_AIR_POKOK', 1, ''), ('L2.E2.POOL_AIR_GERAK', 1, '')],
    'OVH_PEML_MESIN': [('L2.E2.POOL_PEML_MESIN_POKOK', 1, ''), ('L2.E2.POOL_PEML_MESIN_GERAK', 1, '')],
    'OVH_PEML_BANG': [('L2.E2.POOL_PEML_BANG', 1, '')],
    'OVH_RT_PABRIK': [('L2.E2.POOL_RT_PABRIK', 1, '')],
    'OVH_MUTU': [('L2.E2.POOL_MUTU', 1, '')],
    'OVH_ASURANSI_PABRIK': [('L2.E2.POOL_ASURANSI_PABRIK', 1, '')],
    'GAJI_POKOK': [('L1.9.GAJI_BULANAN', 1, '')],
    'THR': [('L1.9.THR', 1, '')],
    'BONUS': [('L1.9.BONUS', 1, '')],
    'UPAH_HARIAN': [('L2.E2.UPAH_VARIABEL', 1, ''), ('L2.E2.BIAYA_SHIFT', 1, '')],
    'BPJS_KES': [('L1.9.KES', 1, '')],
    'BPJS_JHT': [('L1.9.JHT', 1, '')],
    'BPJS_JKK': [('L1.9.JKK', 1, '')],
    'BPJS_JKM': [('L1.9.JKM', 1, '')],
    'BPJS_JP': [('L1.9.JP', 1, '')],
    'KIRIM': [('L1.8.KIRIM', 1, '')],
    'KOMISI': [('L1.8.KOMISI', 1, '')],
    'PROMOSI': [('L1.8.PROMOSI', 1, '')],
    'PENY': [('L1.11.PENY', 1, '')],
    'PENY_ROU': [('L1.12.PENY_ROU', 1, '')],
    'GA_SEWA_KANTOR': [('L1.10.SEWA_KANTOR', 1, '')],
    'GA_PROFESIONAL': [('L1.10.PROFESIONAL', 1, '')],
    'GA_ATK': [('L1.10.ATK', 1, '')],
    'PAJAK_KINI': [('L1.13.PPH', 1, '')],
}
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
