"""Menulis POS-RINCI.csv PRD-60 dari registry (label, dimensi, satuan disalin persis)."""
import csv
D = '/home/claude/backtest/PRD-60/'
IDS = ['L3.PRD60.DENDA_ESTIMASI', 'L2.E7.NILAI_KONTRAK_AWAL', 'L2.E7.RAP_TOTAL', 'L2.E7.VOL_TERPASANG', 'L2.E7.EV_BULAN',
       'L2.E7.PROGRES_KUM', 'L2.E7.BIAYA_KUM', 'L2.E7.EAC', 'L2.E7.POC_KUM', 'L2.E7.PDPT_POC', 'L2.E7.TERMIN_BRUTO',
       'L2.E7.UM_DITERIMA', 'L2.E7.POTONG_UM', 'L2.E7.RETENSI_CAIR', 'L2.E7.TAGIH_PIUTANG', 'L2.E7.ASET_KONTRAK',
       'L2.E7.LIAB_KONTRAK', 'L2.E7.PROVISI_PEML', 'L2.E7.HARGA_BAHAN', 'L2.E7.BELI_UNIT', 'L2.E7.HARGA_RATA',
       'L2.E7.SALDO_MATERIAL', 'L2.E7.BEBAN_USANG', 'L2.E7.BIAYA_BAHAN_R', 'L2.E7.UTILISASI', 'L2.E7.FAKTOR_SERAP',
       'L2.E7.IDLE', 'L2.E7.BIAYA_SUBKON_SEWA', 'L2.E7.UPAH_VARIABEL', 'L2.E7.UPAH_PROYEK', 'L2.E7.POOL_UTIL_LAP_GERAK',
       'L2.E7.POOL_UJI_MUTU_GERAK', 'L2.E7.OVH_PROYEK', 'L2.E7.BIAYA_KONTRAK', 'L2.E7.KAPITAL_PENGEMBANGAN',
       'L2.E7.AMORT_PENGEMBANGAN', 'L2.E7.BEBAN_JUAL_LAIN', 'L3.PRD60.KURS_BEDA_MEMO', 'L3.PRD60.FSLI_19', 'L3.PRD60.TARIF_JAM_MEMO']
reg = {}
for f in ('registry-L2-E7.csv', 'registry-L3-PRD-60.csv'):
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r
with open(D + 'POS-RINCI.csv', 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
    for i in IDS:
        r = reg[i]; assert r['tipe'] == 'RUMUS', i
        w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS), 'pos')
