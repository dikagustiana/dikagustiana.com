"""Menulis POS-RINCI.csv dari daftar id; dimensi, satuan, label diambil dari registry paket (tidak diketik ulang)."""
import csv
D = '/home/claude/backtest/OPS-39/'
IDS = ['L3.OPS39.CW_SHIPMENT', 'L3.OPS39.HARGA_SHIPMENT', 'L3.OPS39.BUY_SHIPMENT'] + ['L2.E6.' + x for x in
       'VOL_SENDIRI PDPT_KOTOR PDPT_TAMBAHAN DISKON PDPT_NETO SEWA_VENDOR UNIT_HARI_SIAP JARAK_TOTAL PAKAI BELI_UNIT HARGA_RATA SALDO_BAHAN BEBAN_SERVIS BEBAN_UJ UPAH_VARIABEL UPAH_ARMADA UTIL_ARMADA FAKTOR_SERAP IDLE OVH_ARMADA HPP'.split()] + \
      ['L3.OPS39.GP_PER_KG', 'L3.OPS39.M3_KONSOL'] + ['L2.E1.' + x for x in
       'VOL_JUAL_BP BELI_UNIT STOK_UNIT UNIT_AKTIVITAS UTILISASI UPAH_VARIABEL OVH_GERAK FAKTOR_SERAP IDLE BIAYA_LAYAN'.split()] + \
      ['L3.OPS39.VOL_KEPABEANAN', 'L3.OPS39.VOL_AGEN', 'L2.E1.PDPT_JASA', 'L2.E1.HPP_JASA']
reg = {}
for f in ['registry-L2-E1.csv', 'registry-L2-E6.csv', 'registry-L3-OPS-39.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r
H = {r['id'] for r in csv.DictReader(open('/tmp/s7/f/OPS-39/hasil.csv', encoding='utf-8'))}
with open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
    for i in IDS:
        r = reg[i]; assert r['tipe'] == 'RUMUS', i; assert i in H, i
        w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS), 'pos')
