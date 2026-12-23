"""Menulis POS-RINCI.csv dari daftar id; dimensi, satuan, label diambil dari registry paket (tidak diketik ulang)."""
import csv
D = '/home/claude/backtest/PRD-13/'
IDS = ['L2.E1.VOL_JUAL_BP', 'L2.E1.PDPT_KOTOR', 'L2.E1.DISKON', 'L2.E1.RETUR', 'L2.E1.PDPT_NETO', 'L2.E1.BIAYA_SALURAN',
       'L2.E1.TRIP', 'L2.E1.BIAYA_KIRIM', 'L2.E1.UNIT_AKTIVITAS', 'L2.E1.JAM_MESIN', 'L2.E1.UTILISASI', 'L2.E1.STOK_TARGET',
       'L2.E1.FAKTOR_TERIMA', 'L2.E1.BELI_UNIT', 'L2.E1.STOK_UNIT', 'L2.E1.HARGA_BELI', 'L2.E1.BELI_RP', 'L2.E1.PROSES_KAP',
       'L2.E1.KLAIM_TERIMA_RP', 'L2.E1.HPP_UNIT', 'L2.E1.HPP_BARANG', 'L2.E1.SALDO_DAGANG', 'L2.E1.PENYISIHAN_SALDO',
       'L2.E1.UPAH_VARIABEL', 'L2.E1.POOL_LISTRIK_GERAK', 'L2.E1.POOL_AIR_GERAK', 'L2.E1.POOL_PEML_ALAT_GERAK', 'L2.E1.OVH_GERAK',
       'L2.E1.FAKTOR_SERAP', 'L2.E1.IDLE', 'L2.E1.OVH_PRODUK', 'L2.E1.UPAH_PRODUK', 'L2.E1.BIAYA_LAYAN',
       'L3.PRD13.PORSI_KONTRAK', 'L3.PRD13.FAKTOR_KERING', 'L3.PRD13.HARGA_BELI_BASAH', 'L3.PRD13.SUSUT_PROSES_HITUNG',
       'L3.PRD13.PORSI_BERISIKO', 'L3.PRD13.UANG_MUKA_PENANGKAR', 'L3.PRD13.BIAYA_PROSES_RP']
reg = {}
for f in ['paket/registry-L2-E1.csv', 'paket/registry-L3-PRD-13.csv']:
    for r in csv.DictReader(open(D + f, encoding='utf-8')): reg[r['id']] = r
with open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
    for i in IDS:
        r = reg[i]; assert r['tipe'] == 'RUMUS', i
        w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS), 'pos')
