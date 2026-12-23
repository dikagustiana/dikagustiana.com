"""Tulis POS-RINCI.csv OPS-38 dari registry (dimensi, satuan, label persis registry)."""
import csv
D = '/home/claude/backtest/OPS-38/'
reg = {}
for f in ['registry-L2-E6.csv', 'registry-L3-OPS-38.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r
IDS = ['L3.OPS38.HARI_TIDAK_SIAP', 'L2.E6.UNIT_HARI_SIAP', 'L3.OPS38.HARI_LAYAR', 'L3.OPS38.HARI_VOYAGE', 'L3.OPS38.HARI_VOYAGE_RATA',
       'L3.OPS38.HARGA_VOYAGE', 'L2.E6.MUATAN_EFEKTIF', 'L2.E6.PDPT_KOTOR', 'L3.OPS38.JAM_LEWAT_LAYTIME', 'L2.E6.PDPT_LEWAT', 'L2.E6.KLAIM',
       'L2.E6.PDPT_NETO', 'L2.E6.JARAK_TOTAL', 'L2.E6.PAKAI', 'L2.E6.BELI_UNIT', 'L2.E6.HARGA_RATA', 'L2.E6.SALDO_BAHAN', 'L2.E6.BEBAN_BBM',
       'L2.E6.BEBAN_RUTE', 'L2.E6.BEBAN_TANGANI', 'L2.E6.SEWA_VENDOR', 'L2.E6.BEBAN_SERVIS', 'L2.E6.KASBON_SALDO', 'L2.E6.PIUTANG_KLAIM',
       'L2.E6.DOCKING_AMORT', 'L2.E6.DOCKING_SALDO', 'L2.E6.PENY_UNIT', 'L2.E6.LABA_LEPAS', 'L2.E6.ASET_UNIT_SALDO', 'L2.E6.UPAH_VARIABEL',
       'L2.E6.UPAH_ARMADA', 'L2.E6.POOL_ASURANSI', 'L2.E6.POOL_BENGKEL_GERAK', 'L2.E6.POOL_UTILITAS_GERAK', 'L2.E6.HARI_JALAN',
       'L2.E6.FAKTOR_SERAP', 'L2.E6.IDLE', 'L2.E6.OVH_ARMADA', 'L2.E6.HPP', 'L3.OPS38.TCE_HARI']
with open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
    for i in IDS:
        r = reg[i]; assert r['tipe'] == 'RUMUS', i
        w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS), 'pos')
