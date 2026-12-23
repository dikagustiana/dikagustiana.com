"""Menulis POS-RINCI.csv dari daftar id; dimensi, satuan, label diambil dari registry paket (tidak diketik ulang)."""
import csv
D = '/home/claude/backtest/OPS-35/'
IDS = ['L2.E1.VOL_JUAL_BP', 'L2.E1.PDPT_KOTOR', 'L2.E1.DISKON', 'L2.E1.RETUR', 'L2.E1.PDPT_NETO', 'L2.E1.BIAYA_SALURAN',
       'L2.E1.TRIP', 'L2.E1.BIAYA_KIRIM', 'L2.E1.UNIT_AKTIVITAS', 'L2.E1.JAM_ORANG', 'L2.E1.UTILISASI', 'L2.E1.UTIL_RUANG',
       'L2.E1.STOK_TARGET', 'L2.E1.BELI_UNIT', 'L2.E1.STOK_UNIT', 'L2.E1.HARGA_BELI', 'L2.E1.BELI_RP', 'L2.E1.RABAT_BELI_RP',
       'L2.E1.KLAIM_TERIMA_RP', 'L2.E1.PP_RP', 'L2.E1.HPP_UNIT', 'L2.E1.HPP_BARANG', 'L2.E1.SALDO_DAGANG', 'L2.E1.PENYISIHAN_SALDO',
       'L2.E1.INSENTIF_RP', 'L2.E1.KLAIM_BARANG', 'L2.E1.KLAIM_TERHITUNG', 'L2.E1.PIUTANG_PRINSIPAL', 'L2.E1.SALDO_PEMBIAYAAN',
       'L2.E1.UPAH_VARIABEL', 'L2.E1.OVH_GERAK', 'L2.E1.FAKTOR_SERAP', 'L2.E1.IDLE', 'L2.E1.OVH_PRODUK', 'L2.E1.UPAH_PRODUK',
       'L3.OPS35.VOLUME_RFQ', 'L3.OPS35.PEMENUHAN_GABUNG', 'L3.OPS35.LANDED_ASUMSI', 'L3.OPS35.HARGA_JUAL_PENAWARAN', 'L3.OPS35.JAM_AWAK_UNIT']
reg = {}
for f in ['paket/registry-L2-E1.csv', 'paket/registry-L3-OPS-35.csv']:
    for r in csv.DictReader(open(D + f, encoding='utf-8')): reg[r['id']] = r
H = {r['id'] for r in csv.DictReader(open('/tmp/s7/f/OPS-35/hasil.csv', encoding='utf-8'))}
assert len(IDS) == len(set(IDS))
with open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
    for i in IDS:
        r = reg[i]; assert r['tipe'] == 'RUMUS', i; assert i in H, i
        w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS), 'pos')
