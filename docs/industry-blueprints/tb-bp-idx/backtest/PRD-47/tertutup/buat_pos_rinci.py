"""Menulis POS-RINCI.csv PRD-47 dari daftar id; dimensi, satuan, dan label disalin dari registry paket."""
import csv
D = '/home/claude/backtest/PRD-47/'
ID = ['L3.PRD47.VOL_DITERIMA', 'L3.PRD47.PASOK_STRUKTUR', 'L2.E2.INPUT_STASIUN', 'L2.E2.VOL_PROD', 'L2.E2.UTIL_PENENTU', 'L2.E2.FAKTOR_SERAP',
      'L2.E2.SHIFT_AKTIF', 'L2.E2.BIAYA_SHIFT', 'L2.E2.SHIFT_PRODUK', 'L2.E2.PDPT_NETO', 'L3.PRD47.KIRIM_TOTAL', 'L2.E2.BELI_RP',
      'L2.E2.HARGA_RATA', 'L2.E2.UPAH_VARIABEL', 'L2.E2.IF_UPAH_VARIABEL', 'L2.E2.UPAH_PRODUK', 'L2.E2.ENERGI', 'L2.E2.POOL_LISTRIK_GERAK',
      'L2.E2.IDLE', 'L2.E2.OVH_PRODUK', 'L2.E2.HPP_UNIT', 'L2.E2.HPP', 'L2.E2.SALDO_JADI', 'L2.E2.IF_PDPT_INTERNAL',
      'L2.E7.RAP_TOTAL', 'L2.E7.NILAI_KONTRAK_AWAL', 'L2.E7.NILAI_VO_SAH', 'L2.E7.PROGRES_KUM', 'L2.E7.EAC', 'L2.E7.POC_KUM',
      'L2.E7.PDPT_POC', 'L2.E7.POTONG_UM', 'L2.E7.TAGIH_PIUTANG', 'L2.E7.ASET_KONTRAK', 'L2.E7.BELI_RP', 'L2.E7.UPAH_VARIABEL',
      'L2.E7.UPAH_PROYEK', 'L2.E7.IDLE', 'L2.E7.BIAYA_KONTRAK']
reg = {}
for f in ['registry-L2-E2.csv', 'registry-L2-E7.csv', 'registry-L3-PRD-47.csv']:
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): reg[r['id']] = r
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8'))
w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in ID:
    r = reg[i]; assert r['tipe'] == 'RUMUS', i
    w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(ID), 'baris')
