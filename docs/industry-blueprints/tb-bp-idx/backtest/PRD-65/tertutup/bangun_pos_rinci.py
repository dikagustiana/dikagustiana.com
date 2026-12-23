"""Menulis POS-RINCI.csv PRD-65 dari registry (label, dimensi, satuan disalin persis)."""
import csv
D = '/home/claude/backtest/PRD-65/'
reg = {}
for f in ['paket/registry-L2-E3.csv', 'paket/registry-L3-PRD-65.csv']:
    for r in csv.DictReader(open(D + f, encoding='utf-8')): reg[r['id']] = r
IDS = '''L2.E3.INPUT_STASIUN L2.E3.VOL_PROD L2.E3.UTIL_PENENTU L2.E3.JAM_ORANG_P L2.E3.VOL_IKUTAN L2.E3.KREDIT_IKUTAN
L2.E3.PAKAI_M L2.E3.HARGA_BAHAN L2.E3.BELI_RP L2.E3.SALDO_BAHAN L2.E3.ENERGI L2.E3.UPAH_VARIABEL L2.E3.UPAH_PRODUK
L2.E3.OVH_GERAK L2.E3.FAKTOR_SERAP L2.E3.IDLE L2.E3.OVH_PRODUK L2.E3.BIAYA_PROD L2.E3.SALDO_WIP L2.E3.HPP_UNIT L2.E3.HPP
L2.E3.SALDO_JADI L2.E3.PDPT_NETO L2.E3.PITA_TEBUS_UNIT L2.E3.PITA_SALDO L2.E3.RATA_JADI_PUNGUT L2.E3.BEBAN_CUKAI_JUAL
L2.E3.BEBAN_CUKAI_KELUAR L2.E3.BEBAN_CUKAI_HAPUS L2.E3.CUKAI_JADI_SALDO L2.E3.UTANG_CUKAI L2.E3.BEBAN_JAMINAN_CUKAI
L2.E3.CAD_NRV L2.E3.KEM_PENY L2.E3.KEM_HAPUS_RP L2.E3.SALDO_KEMASAN L2.E3.SALDO_JAMINAN
L3.PRD65.CUKAI_BOTOL L3.PRD65.HARI_BDP_TOTAL L3.PRD65.KEMASAN_KELUAR'''.split()
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in IDS:
    r = reg[i]; assert r['tipe'] == 'RUMUS', i
    w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS), 'baris')
