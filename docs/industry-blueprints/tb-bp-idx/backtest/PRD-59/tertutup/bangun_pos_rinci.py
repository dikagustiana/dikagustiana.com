"""Menulis POS-RINCI.csv PRD-59 dari registry paket (kolom id, dimensi, satuan, label_id persis registry)."""
import csv
D = '/home/claude/backtest/PRD-59/'
IDS = ['L3.PRD59.TANAM_POHON', 'L2.E4.MATI', 'L2.E4.CULL', 'L2.E4.PANEN', 'L2.E4.POP', 'L2.E4.EKOR_HARI', 'L2.E4.BOBOT', 'L2.E4.KG_HIDUP',
       'L2.E4.PANEN_KG', 'L2.E4.UTIL_RATA', 'L2.E4.UPAH_VARIABEL', 'L2.E4.BELI_MASUK', 'L2.E4.UPAH_H', 'L2.E4.OVH_H', 'L2.E4.KEMATIAN_RP',
       'L2.E4.BIO_BIAYA', 'L2.E4.ADJ_LEPAS', 'L2.E4.UBAH_NW', 'L2.E4.PDPT_AFKIR', 'L2.E4.JUAL_P', 'L2.E4.HPP_KG', 'L2.E4.SALDO_HASIL',
       'L2.E3.VOL_PROD', 'L2.E3.INPUT_STASIUN', 'L2.E3.SHIFT_AKTIF', 'L2.E3.BIAYA_SHIFT', 'L2.E3.FAKTOR_SERAP', 'L2.E3.IDLE', 'L2.E3.BELI_RP',
       'L2.E3.UPAH_VARIABEL', 'L2.E3.OVH_PRODUK', 'L2.E3.BIAYA_PROD', 'L2.E3.HPP_UNIT', 'L2.E3.AFKIR', 'L2.E3.SALDO_JADI', 'L2.E3.PDPT_NETO',
       'L3.PRD59.PUNGUTAN_BULAN', 'L3.PRD59.PENY_JALAN', 'L2.E3.SALDO_ASET_LAIN', 'L2.IF.PDPT_INTERNAL']
reg = {}
for f in ['registry-L2-E3.csv', 'registry-L2-E4.csv', 'registry-L2-IF.csv', 'registry-L3-PRD-59.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r
with open(D + 'POS-RINCI.csv', 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
    for i in IDS:
        r = reg[i]; assert r['tipe'] == 'RUMUS', i
        w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS), 'pos')
