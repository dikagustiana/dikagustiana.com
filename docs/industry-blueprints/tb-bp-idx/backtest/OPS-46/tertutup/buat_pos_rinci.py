"""Menulis POS-RINCI.csv dari registry (dimensi, satuan, label apa adanya)."""
import csv
D = '/home/claude/backtest/OPS-46/'
reg = {}
for f in ['paket/registry-L2-E7.csv', 'paket/registry-L3-OPS-46.csv']:
    for r in csv.DictReader(open(D + f, encoding='utf-8')): reg[r['id']] = r
E7 = '''BEBAN_JUAL_LAIN RAP_TOTAL NILAI_KONTRAK_AWAL HARGA_KONTRAK NILAI_VO_SAH NILAI_EFEKTIF VOL_TERPASANG EV_BULAN PROGRES_KUM
BIAYA_KUM EAC POC_KUM PDPT_POC TERMIN_BRUTO POTONG_UM UM_SALDO RETENSI_CAIR RETENSI_SALDO TAGIH_PIUTANG ASET_KONTRAK LIAB_KONTRAK
PROVISI_PEML BEBAN_RUGI PAKAI_M BELI_RP HARGA_RATA SALDO_MATERIAL BIAYA_BAHAN_R BEBAN_USANG UTILISASI BIAYA_SUBKON_SEWA
UPAH_VARIABEL UPAH_PROYEK POOL_UTIL_LAP_GERAK POOL_UJI_MUTU_GERAK OVH_GERAK FAKTOR_SERAP IDLE OVH_PROYEK BIAYA_KONTRAK'''.split()
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for k in E7:
    r = reg['L2.E7.' + k]; assert r['tipe'] == 'RUMUS'
    w.writerow([r['id'], r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(E7))
