"""Menulis POS-RINCI.csv PRD-16 dari registry (label, dimensi, satuan disalin persis)."""
import csv
D = '/home/claude/backtest/PRD-16/'
reg = {}
for f in ['paket/registry-L2-E3.csv', 'paket/registry-L3-PRD-16.csv']:
    for r in csv.DictReader(open(D + f, encoding='utf-8')): reg[r['id']] = r
IDS = '''L2.E3.INPUT_STASIUN L2.E3.INPUT_UNIT L2.E3.VOL_PROD L2.E3.JAM_MESIN L2.E3.JAM_TERSEDIA L2.E3.UTIL_PENENTU L2.E3.SHIFT_AKTIF L2.E3.BIAYA_SHIFT
L2.E3.JAM_MESIN_P L2.E3.JAM_ORANG_P
L2.E3.VOL_IKUTAN L2.E3.KREDIT_IKUTAN L2.E3.VOL_JUAL_IKUTAN L2.E3.PDPT_IKUTAN L2.E3.HPP_IKUTAN L2.E3.SALDO_IKUTAN
L2.E3.PAKAI_M L2.E3.HARGA_BAHAN L2.E3.BELI_RP L2.E3.SALDO_BAHAN L2.E3.ENERGI L2.E3.UPAH_VARIABEL L2.E3.UPAH_PRODUK
L2.E3.POOL_GERAK_TOTAL L2.E3.FAKTOR_SERAP L2.E3.IDLE L2.E3.OVH_PRODUK
L2.E3.BIAYA_PROD L2.E3.SALDO_WIP L2.E3.HPP_UNIT L2.E3.HPP L2.E3.AFKIR L2.E3.SALDO_JADI L2.E3.PDPT_NETO
L2.E3.TERMIN_BULAN L2.E3.PDPT_PROGRES L2.E3.SALDO_ASET_KONTRAK L2.E3.SALDO_LIAB_KONTRAK
L3.PRD16.HARGA_DAFTAR L3.PRD16.GAS_EFEKTIF'''.split()
assert len(IDS) == len(set(IDS))
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in IDS:
    r = reg[i]; assert r['tipe'] == 'RUMUS', i
    w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS), 'baris')
