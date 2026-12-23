"""Menulis POS-RINCI.csv dari daftar id; dimensi, satuan, dan label diambil dari registry paket."""
import csv
D = '/home/claude/backtest/OPS-51/'
REG = {}
for f in ('registry-L2-E5.csv', 'registry-L3-OPS-51.csv'):
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): REG[r['id']] = r
X = 'SISWA_LANJUT SISWA_BARU SISWA_DIMINTA UP_BULAN TARIF_EFEKTIF UANG_PANGKAL_TERIMA HONOR_PER_KURSI'.split()
E = ('KAP_BULAN TERJUAL DITOLAK OKUPANSI_TOTAL PDPT_KOTOR DISKON PDPT_NETO VOL_LAYANAN PDPT_LAYANAN PDPT_NETO_KANAL DIAKUI_MUKA SALDO_MUKA '
     'JAM_ORANG_T JAM_MESIN_T UPAH_VARIABEL UPAH_T PAKAI_M BELI_RP HARGA_RATA SALDO_BAHAN ENERGI_Q POOL_LISTRIK_GERAK POOL_AIR_GERAK '
     'POOL_PEML_ALAT_GERAK OVH_GERAK FAKTOR_SERAP IDLE OVH_T HPP_T HPP_Q').split()
Z = 'F_SPP F_GURU BIAYA_PER_KURSI'.split()
ids = ['L3.OPS51.' + x for x in X] + ['L2.E5.' + x for x in E] + ['L3.OPS51.' + x for x in Z]
with open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
    for i in ids: r = REG[i]; w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(ids), 'pos')
