"""Menulis POS-RINCI.csv PRD-17 dari daftar id; dimensi, satuan, label diambil dari registry paket."""
import csv
D = '/home/claude/backtest/PRD-17/'
ID = """L2.E2.INPUT_STASIUN L2.E2.OUTPUT_STASIUN L2.E2.INPUT_UNIT L2.E2.VOL_PROD L2.E2.STOK_JADI_UNIT
L3.PRD17.HENTI_TOTAL L2.E2.JAM_TERSEDIA L2.E2.JAM_MESIN L2.E2.JAM_MESIN_P L2.E2.JAM_ORANG_P L2.E2.UTIL_PENENTU L2.E2.FAKTOR_SERAP
L2.E2.SHIFT_AKTIF L2.E2.BIAYA_SHIFT L2.E2.SHIFT_PRODUK
L3.PRD17.HARGA_JUAL_RESIN L2.E2.PDPT_KOTOR L2.E2.PDPT_NETO L2.E2.PDPT_GRADE2
L3.PRD17.RESEP_CAMPURAN L3.PRD17.HARGA_LANDED L2.E2.PAKAI L2.E2.PAKAI_M L2.E2.BELI_RP L2.E2.HARGA_RATA L2.E2.SALDO_BAHAN
L2.E2.UPAH_VARIABEL L2.E2.UPAH_VAR_PRODUK L2.E2.UPAH_PRODUK L2.E2.ENERGI
L2.E2.POOL_LISTRIK_GERAK L2.E2.POOL_NILAI L2.E2.IDLE L2.E2.OVH_GERAK L2.E2.OVH_PRODUK
L2.E2.BIAYA_PROD L2.E2.SALDO_WIP L2.E2.HPP_UNIT L2.E2.HPP L2.E2.SALDO_JADI""".split()
reg = {}
for f in ['registry-L2-E2.csv', 'registry-L3-PRD-17.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', encoding='utf-8', newline=''), lineterminator='\n')
w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in ID:
    r = reg[i]; assert r['tipe'] == 'RUMUS', i
    w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(ID), 'pos rinci')
