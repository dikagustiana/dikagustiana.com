"""Menulis POS-RINCI.csv PRD-57 dari registry (label, dimensi, satuan disalin persis)."""
import csv
D = '/home/claude/backtest/PRD-57/'
reg = {}
for f in ['paket/registry-L2-E3.csv', 'paket/registry-L3-PRD-57.csv']:
    for r in csv.DictReader(open(D + f, encoding='utf-8')): reg[r['id']] = r
IDS = '''L3.PRD57.PRODUKSI_ENT L3.PRD57.PRODUKSI_BOE L3.PRD57.PULIH_VOL L3.PRD57.HAK_VOL L3.PRD57.HARGA_REAL L3.PRD57.KLAIM_DMO
L2.E3.VOL_JUAL_BP L2.E3.PDPT_NETO L3.PRD57.NILAI_HAK L2.E3.PDPT_PROGRES L2.E3.SALDO_ASET_KONTRAK L2.E3.SALDO_LIAB_KONTRAK
L2.E3.VOL_PROD L2.E3.INPUT_STASIUN L2.E3.JAM_MESIN L2.E3.JAM_TERSEDIA L2.E3.UTIL_PENENTU L2.E3.FAKTOR_SERAP L2.E3.IDLE L2.E3.JAM_ORANG_P
L2.E3.PAKAI_M L2.E3.BELI_RP L2.E3.SALDO_BAHAN L2.E3.ENERGI L2.E3.UPAH_PRODUK L2.E3.OVH_GERAK L2.E3.OVH_PRODUK L2.E3.BIAYA_PROD
L2.E3.HPP_UNIT L2.E3.HPP L2.E3.SALDO_JADI
L3.PRD57.ROYALTI_BULAN L3.PRD57.TARIF_DEPLESI L3.PRD57.DEPLESI_BULAN L3.PRD57.SALDO_EE L3.PRD57.SALDO_DEPL L3.PRD57.PROVISI_BULAN
L2.E3.SALDO_PROVISI_LAIN L3.PRD57.CAPEX_TOTAL L3.PRD57.TALANGAN_MITRA'''.split()
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in IDS:
    r = reg[i]; assert r['tipe'] == 'RUMUS', i
    w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS), 'baris')
