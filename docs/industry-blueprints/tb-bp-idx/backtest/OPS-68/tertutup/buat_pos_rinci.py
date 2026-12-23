"""Menulis ../POS-RINCI.csv dari registry (label, satuan, dimensi apa adanya)."""
import csv
D = '/home/claude/backtest/OPS-68/'
reg = {r['id']: r for f in ('L1', 'L2-E8', 'L2-E12', 'L2-IF', 'L3-OPS-68') for r in csv.DictReader(open(D + f'paket/registry-{f}.csv', encoding='utf-8'))}
IDS = ['L2.E12.' + x for x in ('KOMISI_BATAL PDPT_NETO TAGIH_KREDIT SETOR_T DANA_TITIPAN PIUT_REFUND UTANG_PEMASOK UM_PELANGGAN SALDO_BLOK HANGUS_RP DEPOSIT BIAYA_TUR UTANG_BIAYA '
       'UPAH_KANAL POOL_PUSAT_LAYANAN_GERAK FAKTOR_SERAP IDLE OVH_KANAL BIAYA_LANGSUNG PPN_PIUTANG').split()]
IDS += ['L2.E8.' + x for x in ('VOL_KERJA_P PDPT_NETO PDPT_TAGIH_DINAS ASET_BELUM_TAGIH DIAKUI_DARI_MUKA TAGIHAN JAM_DIBUTUHKAN UTIL_PENENTU TERSERAP_PCT JAM_ORANG_P JAM_ALAT_P HARGA_RATA '
        'UPAH_PRODUK BENCH IDLE OVH_PRODUK HPP').split()]
IDS += ['L2.IF.PDPT_INTERNAL', 'L3.OPS68.HC_PITCH', 'L3.OPS68.SELISIH_MODAL_KERJA_MEDIA']
w = csv.writer(open(D + 'POS-RINCI.csv', 'w', newline='', encoding='utf-8')); w.writerow(['id', 'dimensi', 'satuan', 'label_id'])
for i in IDS: r = reg[i]; assert r['tipe'] == 'RUMUS'; w.writerow([i, r['dimensi'] or '-', r['satuan'], r['label_id']])
print(len(IDS))
