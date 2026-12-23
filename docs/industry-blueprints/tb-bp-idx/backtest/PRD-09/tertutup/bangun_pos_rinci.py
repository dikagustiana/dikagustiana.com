"""Menulis POS-RINCI.csv PRD-09: label, dimensi, dan satuan disalin dari registry."""
import csv
D = '/home/claude/backtest/PRD-09/'
IDS = ['L2.E4.POP', 'L2.E4.EKOR_HARI', 'L2.E4.UMUR', 'L2.E4.HASIL_KG', 'L2.E4.JAM_ORANG_H', 'L2.E4.JAM_KURANG', 'L2.E4.SALDO_HASIL',
       'L2.E4.UPAH_VARIABEL', 'L2.E4.PAKAI_M', 'L2.E4.BELI_RP', 'L2.E4.UTIL_RATA', 'L2.E4.UPAH_H', 'L2.E4.OVH_H', 'L2.E4.KAPITAL',
       'L2.E4.KEMATIAN_RP', 'L2.E4.AMORT', 'L2.E4.BIO_BIAYA', 'L2.E4.HPP_KG', 'L2.E4.JUAL_P', 'L2.E4.IF_HPP',
       'L2.E3.VOL_PROD', 'L2.E3.INPUT_UNIT', 'L2.E3.UTIL_PENENTU', 'L2.E3.FAKTOR_SERAP', 'L2.E3.UPAH_VARIABEL', 'L2.E3.PAKAI_M',
       'L2.E3.HARGA_BAHAN', 'L2.E3.BELI_RP', 'L2.E3.VOL_IKUTAN', 'L2.E3.PDPT_IKUTAN', 'L2.E3.SALDO_IKUTAN', 'L2.E3.KREDIT_IKUTAN',
       'L2.E3.OVH_PRODUK', 'L2.E3.BIAYA_PROD', 'L2.E3.HPP_UNIT', 'L2.E3.IDLE', 'L2.E3.IF_HPP',
       'L2.IF.PDPT_INTERNAL', 'L2.IF.UPAH_VARIABEL']
reg = {}
for f in ['registry-L2-E3.csv', 'registry-L2-E4.csv', 'registry-L2-IF.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8'))
w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in IDS:
    r = reg[i]; assert r['tipe'] == 'RUMUS', i
    w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS))
