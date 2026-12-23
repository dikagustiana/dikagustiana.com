"""Menulis POS-RINCI.csv dari daftar id; dimensi, satuan, label diambil dari registry paket (tidak diketik ulang)."""
import csv
D = '/home/claude/backtest/OPS-79/'
IDS = ['L3.OPS79.TIKET_DIMUKA_NETO', 'L3.OPS79.BEBAN_PENJUALAN_KANAL', 'L3.OPS79.PENYISIHAN_KEMBALI'] + ['L2.E5.' + x for x in
       ('KAP_BULAN TERJUAL OKUPANSI_TOTAL PDPT_NETO PDPT_LAYANAN PDPT_NETO_KANAL SALDO_MUKA SALDO_PUNGUT ASET_KONTRAK SALDO_PIUT_KOMP SALDO_PROVISI '
        'SALDO_BAHAN ENERGI_T UPAH_T OVH_GERAK OVH_T IDLE HPP_T HPP_Q').split()] + ['L2.E6.' + x for x in
       ('UNIT_HARI_SIAP JARAK_TOTAL BELI_UNIT HARGA_RATA BEBAN_BBM BEBAN_SERVIS BEBAN_RUTE UTIL_ARMADA UPAH_VARIABEL UPAH_ARMADA DOCKING_SALDO '
        'ASET_UNIT_SALDO PENY_UNIT OVH_ARMADA IDLE HPP').split()] + ['L3.OPS79.LABA_KOTOR_PER_PERJALANAN', 'L3.OPS79.PERAWATAN_PER_PERJALANAN']
reg = {}
for f in ['registry-L2-E5.csv', 'registry-L2-E6.csv', 'registry-L3-OPS-79.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r
H = {r['id'] for r in csv.DictReader(open('/tmp/s7/f/OPS-79/hasil.csv', encoding='utf-8'))}
with open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
    for i in IDS:
        r = reg[i]; assert r['tipe'] == 'RUMUS', i; assert i in H, i
        w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS), 'pos')
