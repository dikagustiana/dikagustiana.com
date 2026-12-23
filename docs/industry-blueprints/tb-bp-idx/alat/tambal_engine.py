"""Tambal seragam semua engine (idempoten): porsi biaya bersama, porsi penjualan internal, ekspor antarmuka baru.
Pakai: python3 -I tambal_engine.py <folder bp> [E1 E3 ...]"""
import csv, glob, os, re, sys
BP = sys.argv[1]
HANYA = set(sys.argv[2:])  # kosong = semua engine
BERSAMA = ['L1.9.BIAYA_SDM[k=LANGSUNG]', 'L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG]', 'L1.9.BIAYA_SDM[k=STAF_PABRIK]',
           'L1.11.PENY_TUJUAN[u=PABRIK]', 'L1.12.PENY_ROU_TUJUAN[u=PABRIK]']
BARU = {'BEBAN_KEUANGAN': ('Beban keuangan dari engine', 'Engine finance cost'),
        'ASET_TETAP_LAIN': ('Aset tetap yang dikelola engine', 'Engine-managed fixed assets'),
        'CAPEX_LAIN': ('Pengeluaran aset tetap engine', 'Engine capital expenditure'),
        'PENY_LAIN': ('Penyusutan dan amortisasi aset engine', 'Engine depreciation and amortisation'),
        'PELEPASAN_LAIN': ('Hasil kas pelepasan aset engine', 'Cash proceeds from engine asset disposals'),
        'LABA_LEPAS_LAIN': ('Laba atau rugi pelepasan aset engine', 'Gain or loss on engine asset disposals'),
        'INVESTASI': ('Saldo investasi, penyertaan, dan pinjaman ke anak', 'Investments and loans to subsidiaries'),
        'PDPT_INVESTASI_USAHA': ('Pendapatan investasi sebagai usaha pokok', 'Investment income as core business'),
        'PDPT_INVESTASI_LAIN': ('Pendapatan investasi di bawah laba usaha', 'Investment income below operating profit'),
        'NONKAS_INVESTASI': ('Pendapatan investasi dikurangi kas diterima', 'Investment income less cash received'),
        'OCI_INVESTASI': ('Perubahan nilai wajar investasi lewat OCI', 'Fair value changes through OCI'),
        'ARUS_INVESTASI_NETO': ('Arus kas investasi neto engine', 'Engine net investing cash flow'),
        'PPH_FINAL_BEBAN': ('Beban PPh final', 'Final tax expense'),
        'PPH_FINAL_SETOR': ('PPh final disetor', 'Final tax paid'),
        'KOREKSI_FISKAL': ('Koreksi fiskal dari engine', 'Engine fiscal adjustments'),
        'KAS_DIBATASI': ('Kas dibatasi terkait operasi', 'Operating restricted cash'),
        'BUNGA_DIKAPITALISASI': ('Bunga pinjaman yang dikapitalisasi engine', 'Interest capitalised by engine'),
        'BEBAN_JUAL_NONKAS': ('Bagian beban penjualan engine yang nonkas atau tanpa PPN', 'Non-cash engine selling expense')}
for f in sorted(glob.glob(os.path.join(BP, 'registry-L2-E*.csv'))):
    e = re.search(r'L2-(E\d+)', f).group(1); E = f'L2.{e}'
    if HANYA and e not in HANYA: continue
    rd = csv.DictReader(open(f, encoding='utf-8')); kol = rd.fieldnames; rows = list(rd); ids = {r['id'] for r in rows}
    def baris(**kv):
        r = {k: '' for k in kol}; r.update(lapis='2', dimensi='-'); r.update(kv); return r
    porsi = f'{E}.PORSI_BERSAMA'
    for r in rows:
        if r['id'] == f'{E}.IF_SDM_DISERAP':
            r['rumus'] = f"{porsi} * (" + ' + '.join(BERSAMA) + ")"; continue
        if r['id'] == f'{E}.UPAH_PRODUK' and f'{E}.IF_UPAH_VARIABEL' in r['rumus']:
            # A-02 (T-02): upah langsung terlusur ditulis final di sumber (PORSI_BERSAMA sudah membungkus BIAYA_SDM[LANGSUNG]
            # dan upah variabel engine sendiri dikurangkan); jangan dibungkus atau diganti lagi
            assert f'(L1.9.BIAYA_SDM[k=LANGSUNG] * {porsi})' in r['rumus'], r['id']
            continue
        rm = r['rumus']
        for ref in BERSAMA:
            if ref in rm and f'({ref} * {porsi})' not in rm:
                rm = rm.replace(ref, f'({ref} * {porsi})')
        rm = rm.replace('L1.9.UPAH_HARIAN[k=LANGSUNG]', f'{E}.IF_UPAH_VARIABEL')
        r['rumus'] = rm
    if porsi not in ids:
        rows.append(baris(id=porsi, bagian='4', label_id='Porsi biaya bersama yang dipikul engine ini', label_en='Share of shared cost borne by this engine',
                          satuan='%', tipe='ASUMSI', arus_saldo='TARIF', langkah='PRD PR-H',
                          catatan='SDM langsung, SDM pabrik, dan penyusutan pabrik di lapis umum; isi penuh bila paket hanya berisi engine ini; jumlah antar-engine diperiksa L1.9.CEK_SDM_BERSAMA'))
    ifp = next(r for r in rows if r['id'] == f'{E}.IF_PDPT_NETO')
    dc = 'c' in ifp['dimensi'].split(',')
    pint = f'{E}.PORSI_INTERNAL'
    if pint not in ids:
        rows.append(baris(id=pint, bagian='3', label_id='Porsi penjualan ke engine lain dalam paket', label_en='Share of sales to other engines in package',
                          satuan='%', tipe='ASUMSI', arus_saldo='TARIF', dimensi='c' if dc else '-', langkah='IC IC-C',
                          catatan='Isi hanya untuk kanal transfer internal; dieliminasi dari pendapatan, beban pokok, piutang, dan PPN di lapis umum'))
    ix = '[c]' if dc else ''
    dp = next(r for r in rows if r['id'] == f'{E}.IF_DASAR_PIUTANG')
    if pint not in dp['rumus']:
        dp['rumus'] = f"({dp['rumus']}) * (L1.0.SATU - {pint}{ix})"
    ekspor = {'SDM_DISERAP': ('Rp', 'SUBTOTAL', '-', f"{porsi} * (" + ' + '.join(BERSAMA) + ")", 'Ekspor: biaya bersama lapis umum yang dipikul engine', 'Export: shared cost absorbed by engine'),
              'PDPT_INTERNAL': ('Rp', 'SUBTOTAL', '-', f"JUMLAH_c({E}.IF_PDPT_NETO[c] * {pint}[c])" if dc else f"{E}.IF_PDPT_NETO * {pint}", 'Ekspor: penjualan ke engine lain dalam paket', 'Export: sales to other engines in package'),
              'DASAR_PPN': ('Rp', 'SUBTOTAL', dp['dimensi'], f"{E}.IF_DASAR_PIUTANG" + ('[c]' if 'c' in dp['dimensi'] else ''), 'Ekspor: dasar PPN keluaran per kanal', 'Export: output VAT base by channel')}
    for k, (a, b) in BARU.items():
        ekspor[k] = ('Rp', 'SUBTOTAL', '-', 'L1.0.NOL', 'Ekspor: ' + a.lower(), 'Export: ' + b.lower())
    ekspor['DASAR_PPN_MASUKAN'] = ('Rp', 'SUBTOTAL', '-', f'{E}.IF_CAPEX_LAIN', 'Ekspor: dasar PPN masukan engine tanpa utang lapis umum', 'Export: engine input VAT base')
    for k, (sat, ars, dim, rm, li, le) in ekspor.items():
        i = f'{E}.IF_{k}'
        if i not in ids:
            rows.append(baris(id=i, bagian='0', label_id=li, label_en=le, satuan=sat, tipe='RUMUS', arus_saldo=ars, rumus=rm, dimensi=dim, fsli='Antarmuka'))
    w = csv.DictWriter(open(f, 'w', newline='', encoding='utf-8'), fieldnames=kol); w.writeheader(); w.writerows(rows)
    print(e, 'ditambal')
