"""Tulis POS-RINCI.csv PRD-77 dari daftar id pilihan penulis; dimensi, satuan, label diambil dari registry paket (baca saja)."""
import csv
P = '/home/claude/backtest/PRD-77/'
IDS = ['L3.PRD77.HENTI_TOTAL_PCT', 'L2.E3.JAM_TERSEDIA', 'L2.E3.INPUT_UNIT', 'L2.E3.FAKTOR_SERAP', 'L2.E3.PAKAI_M', 'L2.E3.BELI_UNIT',
       'L2.E3.HARGA_RATA', 'L2.E3.SALDO_BAHAN', 'L2.E3.ENERGI', 'L2.E3.UPAH_PRODUK', 'L2.E3.OVH_PRODUK', 'L2.E3.IDLE',
       'L2.E3.KREDIT_IKUTAN', 'L2.E3.BIAYA_PROD', 'L2.E3.HPP_IKUTAN', 'L3.PRD77.TOP_BAHAN_BAKAR', 'L3.PRD77.DEPLESI_KOMPONEN',
       'L3.PRD77.PROVISI_BONGKAR_BULAN', 'L2.E3.SALDO_PROVISI_LAIN',
       'L2.E5.KAP_BULAN', 'L2.E5.TERJUAL', 'L2.E5.TAGIH', 'L3.PRD77.TARIF_ENERGI_EFEKTIF', 'L2.E5.PDPT_NETO', 'L2.E5.ASET_KONTRAK',
       'L2.E5.OKUPANSI_TOTAL', 'L2.E5.UPAH_T', 'L2.E5.OVH_T', 'L2.E5.HPP_T', 'L2.E5.IDLE', 'L2.E5.PDPT_KONSTRUKSI',
       'L2.E5.UTANG_KONTRAKTOR', 'L2.E5.BUNGA_KAPITAL', 'L2.E5.AMORT_HAK', 'L2.E5.SALDO_HAK', 'L2.E5.BUNGA_EFEKTIF',
       'L3.PRD77.PENERIMAAN_KAPASITAS_DIJAMIN', 'L2.E5.SALDO_PIUT_KONS', 'L2.IF.HPP']
reg = {}
for f in ['registry-L2-E3.csv', 'registry-L2-E5.csv', 'registry-L2-IF.csv', 'registry-L3-PRD-77.csv']:
    for r in csv.DictReader(open(P + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r
w = csv.writer(open(P + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8'))
w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in IDS:
    r = reg[i]; assert r['tipe'] == 'RUMUS', i
    w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS), 'pos')
