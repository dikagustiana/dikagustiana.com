"""Menulis POS-RINCI.csv PRD-45 dari registry (label, dimensi, satuan disalin persis)."""
import csv
D = '/home/claude/backtest/PRD-45/'
reg = {}
for f in ['paket/registry-L2-E3.csv', 'paket/registry-L3-PRD-45.csv']:
    for r in csv.DictReader(open(D + f, encoding='utf-8')): reg[r['id']] = r
IDS = '''L2.E3.INPUT_STASIUN L2.E3.VOL_PROD L2.E3.JAM_MESIN L2.E3.JAM_TERSEDIA L2.E3.UTIL_PENENTU L2.E3.SHIFT_AKTIF L2.E3.BIAYA_SHIFT
L2.E3.JAM_MESIN_P L2.E3.JAM_ORANG_P
L2.E3.VOL_IKUTAN L2.E3.KREDIT_IKUTAN L2.E3.VOL_JUAL_IKUTAN L2.E3.PDPT_IKUTAN L2.E3.HPP_IKUTAN L2.E3.SALDO_IKUTAN
L2.E3.PAKAI_M L2.E3.HARGA_BAHAN L2.E3.BELI_RP L2.E3.ENERGI L2.E3.UPAH_VARIABEL L2.E3.UPAH_PRODUK
L2.E3.POOL_LISTRIK_GERAK L2.E3.POOL_PEML_MESIN_GERAK L2.E3.OVH_GERAK L2.E3.FAKTOR_SERAP L2.E3.IDLE L2.E3.OVH_PRODUK
L2.E3.BIAYA_PROD L2.E3.SALDO_WIP L2.E3.HPP_UNIT L2.E3.HPP L2.E3.AFKIR L2.E3.SALDO_JADI L2.E3.PDPT_NETO
L2.E3.SALDO_ASET_LAIN L2.E3.SALDO_PROVISI_LAIN L2.E3.SALDO_UTANG_ROYALTI
L3.PRD45.HARGA_DAFTAR L3.PRD45.TARIF_DEPLESI L3.PRD45.TUTUP_TON'''.split()
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in IDS:
    r = reg[i]; assert r['tipe'] == 'RUMUS', i
    w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS), 'baris')
