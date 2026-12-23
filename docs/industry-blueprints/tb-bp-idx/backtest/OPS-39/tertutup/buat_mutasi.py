"""Daftar mutasi OPS-39 (nama, id, lama, baru, bendera hitung_tangan) dan penulis tertutup/MUTASI.csv."""
import csv
M = [
 ('chargeable weight memakai berat yang lebih kecil', 'L3.OPS39.CW_SHIPMENT', 'MAKS(', 'MIN(', 'chargeable weight yang lebih kecil'),
 ('biaya tambahan hanya dari shipment armada sendiri', 'L2.E6.PDPT_TAMBAHAN', 'L2.E6.VOL_BP[v,c]', 'L2.E6.VOL_SENDIRI[v,c]', 'surcharge hanya volume sendiri'),
 ('potongan dihitung atas tarif dasar dan biaya tambahan', 'L2.E6.DISKON', 'L2.E6.PDPT_KOTOR[v,c] * ', '(L2.E6.PDPT_KOTOR[v,c] + L2.E6.PDPT_TAMBAHAN[v,c]) * ', 'potongan termasuk surcharge'),
 ('beban carrier dari seluruh shipment', 'L2.E6.SEWA_VENDOR', 'L2.E6.VOL_SUBKON[v,c]', 'L2.E6.VOL_BP[v,c]', 'beban carrier dari seluruh volume'),
 ('uang jalan dari seluruh shipment', 'L2.E6.BEBAN_UJ', 'L2.E6.VOL_SENDIRI[v,c]', 'L2.E6.VOL_BP[v,c]', 'uang jalan dari seluruh volume'),
 ('km kosong sebagai tambahan persen atas km bermuatan', 'L2.E6.JARAK_TOTAL', 'L2.E6.JARAK_MUAT[v] / (L1.0.SATU - L2.E6.KOSONG_PCT[v])', 'L2.E6.JARAK_MUAT[v] * (L1.0.SATU + L2.E6.KOSONG_PCT[v])', 'jarak kosong sebagai tambahan persen'),
 ('target stok input memakai pemakaian bulan itu', 'L2.E6.STOK_TARGET', 'BERIKUT(L2.E6.PAKAI_M[m])', 'L2.E6.PAKAI_M[m]', 'target stok armada memakai pemakaian bulan itu'),
 ('beban input dinilai harga beli bulan itu', 'L2.E6.BIAYA_INPUT', 'L2.E6.HARGA_RATA[m]', 'L2.E6.HARGA_INPUT[m]', 'beban input dinilai harga beli'),
 ('utilisasi armada memakai shipment vendor juga', 'L2.E6.HARI_JALAN', 'L2.E6.VOL_SENDIRI_V[v]', 'L2.E6.VOL_JUAL_V[v]', 'utilisasi memakai seluruh volume'),
 ('tarif bengkel dikalikan unit-hari terpakai', 'L2.E6.POOL_BENGKEL_GERAK', 'L2.E6.UNIT_HARI_SIAP[v]', 'L2.E6.HARI_JALAN[v]', 'tarif bengkel dikali unit-hari terpakai'),
 ('premi asuransi setahun dibebankan sebulan', 'L2.E6.POOL_ASURANSI', ' / L1.0.BULAN_PER_TAHUN', '', 'asuransi lupa dibagi dua belas'),
 ('upah pengemudi tanpa porsi biaya bersama', 'L2.E6.UPAH_ARMADA', '(L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E6.PORSI_BERSAMA)', 'L1.9.BIAYA_SDM[k=LANGSUNG]', 'upah pengemudi lupa porsi bersama'),
 ('overhead tunai lupa beban carrier', 'L2.E6.IF_OVH_TUNAI', ' + L2.E6.SEWA_VENDOR[v]', '', 'overhead tunai lupa beban carrier'),
 ('uang jalan masuk lagi ke overhead tunai', 'L2.E6.IF_OVH_TUNAI', 'L2.E6.BEBAN_SERVIS[v]', 'L2.E6.BEBAN_SERVIS[v] + L2.E6.BEBAN_UJ[v]', 'uang jalan masuk overhead tunai'),
 ('overhead tunai lupa biaya rute', 'L2.E6.IF_OVH_TUNAI', ' + L2.E6.BEBAN_RUTE[v]', '', 'overhead tunai lupa biaya rute'),
 ('m3 konsolidasi lupa m3 per shipment', 'L3.OPS39.M3_KONSOL', ' * L3.OPS39.VOLUME_M3[v=laut LCL konsolidasi,c]', '', 'm3 konsolidasi lupa m3 per shipment'),
 ('volume kepabeanan lupa moda udara', 'L3.OPS39.VOL_KEPABEANAN', ' + L2.E6.VOL_BP[v=udara,c]', '', 'kepabeanan lupa udara'),
 ('volume agen tujuan lupa moda darat', 'L3.OPS39.VOL_AGEN', ' + L2.E6.VOL_BP[v=darat dan domestik,c]', '', 'agen lupa darat'),
 ('volume handling dari m3 diterima bukan m3 keluar', 'L3.OPS39.VOL_HANDLING', 'L2.E1.VOL_JUAL_P[p]', 'L2.E1.BELI_UNIT[p]', 'handling dari m3 diterima'),
 ('biaya langsung jasa lupa indeks inflasi', 'L2.E1.HPP_JASA', ' * L1.1.IDX_INFL', '', 'biaya jasa lupa indeks inflasi'),
 ('m3 diterima lupa selisih terima', 'L2.E1.BELI_UNIT', ' / L2.E1.FAKTOR_TERIMA[p]', '', 'm3 diterima tanpa selisih terima'),
 ('borongan gudang lupa indeks upah', 'L2.E1.UPAH_VARIABEL', ' * L1.1.IDX_UPAH', '', 'borongan gudang lupa indeks upah'),
 ('listrik gudang bertarif lupa indeks inflasi', 'L2.E1.POOL_LISTRIK_GERAK', ' * L1.1.IDX_INFL', '', 'listrik bertarif lupa indeks inflasi'),
 ('penyusutan hak guna di gudang lupa porsi biaya bersama', 'L2.E1.POOL_PENY', '(L1.12.PENY_ROU_TUJUAN[u=PABRIK] * L2.E1.PORSI_BERSAMA)', 'L1.12.PENY_ROU_TUJUAN[u=PABRIK]', 'penyusutan hak guna gudang lupa porsi bersama'),
 ('PPN keluaran lupa pendapatan jasa pendukung', 'L1.13.PPN_KELUARAN', ' + L2.IF.PDPT_SAMPINGAN', '', 'PPN keluaran tanpa jasa pendukung'),
 ('piutang talangan dibagi hari kerja', 'L1.14.PIUTANG_TALANGAN', 'L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'talangan dibagi hari kerja'),
 ('piutang klaim asuransi melebihi klaim bulan itu', 'L2.E6.PIUTANG_KLAIM', 'MIN(L1.0.SATU, L2.E6.HARI_KLAIM / L1.1.HARI_KAL)', '(L2.E6.HARI_KLAIM / L1.1.HARI_KAL)', 'klaim bulan itu tanpa batas'),
 ('piutang klaim asuransi lupa sisa klaim bulan lalu', 'L2.E6.PIUTANG_KLAIM', 'AWAL(JUMLAH_v(L2.E6.KLAIM_PULIH[v]))', 'L1.0.NOL', 'sisa klaim bulan lalu hilang'),
 ('sisa klaim bulan lalu dibagi hari kalender bulan itu', 'L2.E6.PIUTANG_KLAIM', '/ AWAL(L1.1.HARI_KAL)', '/ L1.1.HARI_KAL', 'sisa klaim dibagi hari bulan itu'),
]
if __name__ == '__main__':
    with open('/home/claude/backtest/OPS-39/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['nama', 'id', 'lama', 'baru'])
        for m in M: w.writerow(m[:4])
    print(len(M), 'mutasi')
