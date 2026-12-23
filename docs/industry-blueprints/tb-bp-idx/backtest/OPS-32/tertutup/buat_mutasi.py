"""Daftar mutasi OPS-32 (nama, id, lama, baru, bendera hitung_tangan) dan penulis tertutup/MUTASI.csv."""
import csv
M = [
 ('permintaan tidak dikalikan jumlah toko', 'L3.OPS32.UNIT_PESAN_MODEL', ' * L3.OPS32.JUMLAH_TOKO', '', 'permintaan tanpa jumlah toko'),
 ('promo dari pendapatan kotor bukan setelah diskon', 'L2.E1.PROMO', '(L2.E1.PDPT_KOTOR[p,c] - L2.E1.DISKON[p,c]) * ', 'L2.E1.PDPT_KOTOR[p,c] * ', 'promo dari pendapatan kotor'),
 ('retur dihitung dari pendapatan kotor bukan setelah diskon dan promo', 'L2.E1.RETUR', '(L2.E1.PDPT_KOTOR[p,c] - L2.E1.DISKON[p,c] - L2.E1.PROMO[p,c]) * ', 'L2.E1.PDPT_KOTOR[p,c] * ', 'retur dari pendapatan kotor'),
 ('MDR dari pendapatan kotor bukan neto', 'L2.E1.BIAYA_SALURAN', 'L2.E1.PDPT_NETO[p,c]', 'L2.E1.PDPT_KOTOR[p,c]', 'biaya saluran dari pendapatan kotor'),
 ('subsidi cicilan dari unit dipesan bukan unit terjual', 'L3.OPS32.SUBSIDI_CICILAN', 'L2.E1.UNIT_KANAL[c]', 'JUMLAH_p(L2.E1.VOL_PESAN[p,c])', 'subsidi dari unit dipesan'),
 ('beban garansi dari pendapatan kotor bukan neto', 'L2.E1.BEBAN_GARANSI', 'L2.E1.PDPT_NETO[p,c]', 'L2.E1.PDPT_KOTOR[p,c]', 'garansi dari pendapatan kotor'),
 ('volume jasa dari unit dipesan bukan unit terjual', 'L3.OPS32.VOL_PAKET', 'JUMLAH_p(L2.E1.VOL_JUAL_P[p])', 'JUMLAH_p(JUMLAH_c(L2.E1.VOL_PESAN[p,c]))', 'volume jasa dari unit dipesan'),
 ('suku cadang jasa lupa indeks inflasi', 'L2.E1.HPP_JASA', ' * L1.1.IDX_INFL', '', 'suku cadang lupa indeks inflasi'),
 ('jumlah teknisi tanpa volume jasa', 'L3.OPS32.HC_TEKNISI', 'JUMLAH_v(L2.E1.VOL_JASA[v] * L3.OPS32.JAM_TEKNISI[v])', 'JUMLAH_v(L3.OPS32.JAM_TEKNISI[v])', 'hc teknisi tanpa volume jasa'),
 ('PPN keluaran tanpa pendapatan jasa', 'L1.13.PPN_KELUARAN', ' + L2.IF.PDPT_SAMPINGAN', '', 'PPN keluaran tanpa pendapatan jasa'),
 ('trip memakai hitungan yang lebih kecil', 'L2.E1.TRIP', 'MAKS(JIKA(L2.E1.DROP_TRIP', 'MIN(JIKA(L2.E1.DROP_TRIP', 'trip memakai yang lebih kecil'),
 ('BBM armada lupa indeks inflasi', 'L2.E1.BIAYA_BBM', ' * L1.1.IDX_INFL', '', 'BBM lupa indeks inflasi'),
 ('jasa angkut pihak ketiga untuk seluruh unit kanal', 'L2.E1.BIAYA_ANGKUT', ' * (L1.0.SATU - L2.E1.PORSI_SENDIRI[c])', '', 'jasa angkut untuk seluruh unit'),
 ('target stok memakai penjualan bulan itu bukan bulan berikut', 'L2.E1.STOK_TARGET', 'BERIKUT(L2.E1.VOL_JUAL_P[p])', 'L2.E1.VOL_JUAL_P[p]', 'target memakai penjualan bulan itu'),
 ('hari pengaman lupa hari stok tambahan', 'L3.OPS32.PENGAMAN_TOTAL', ' + L3.OPS32.HARI_STOK_TAMBAH[p]', '', 'pengaman lupa stok tambahan'),
 ('selisih terima lupa unit kurang terima', 'L3.OPS32.SELISIH_TERIMA', ' + L3.OPS32.KURANG_TERIMA_PCT[p]', '', 'selisih terima lupa kurang terima'),
 ('harga perolehan lupa ongkos masuk', 'L2.E1.HARGA_BELI', ' + L2.E1.ONGKOS_MASUK[p]', '', 'harga beli lupa ongkos masuk'),
 ('persen rabat tanpa pencapaian target', 'L3.OPS32.RABAT_PCT', 'L3.OPS32.CAPAI_TARGET[r] * ', '', 'rabat tanpa pencapaian target'),
 ('potongan NRV tanpa dikurangi price protection', 'L3.OPS32.NRV_MODEL_LAMA', 'MAKS(L1.0.NOL, L3.OPS32.PENURUNAN_HARGA_UNIT[p] - L3.OPS32.PP_KUM_UNIT[p])', 'L3.OPS32.PENURUNAN_HARGA_UNIT[p]', 'NRV tanpa dikurangi price protection'),
 ('price protection dikurangkan hanya pada bulan diterima', 'L3.OPS32.PP_KUM_UNIT', 'AWAL(L3.OPS32.PP_KUM_UNIT[p]) + ', '', 'price protection hanya bulan itu'),
 ('potongan NRV dibagi harga perolehan bukan biaya rata-rata', 'L3.OPS32.NRV_MODEL_LAMA', '/ L2.E1.HPP_UNIT[p]', '/ L2.E1.HARGA_BELI[p]', 'NRV dibagi harga perolehan'),
 ('penyisihan untuk seluruh saldo tanpa porsi umur lama', 'L2.E1.PENYISIHAN_SALDO', ' * L2.E1.USANG_PCT[p]', '', 'penyisihan untuk seluruh stok'),
 ('beban pokok barang tidak dikurangi unit retur', 'L2.E1.HPP_BARANG', '(L2.E1.VOL_JUAL_P[p] - L2.E1.UNIT_RETUR[p])', 'L2.E1.VOL_JUAL_P[p]', 'beban pokok tidak dikurangi retur'),
 ('piutang prinsipal tidak dikurangi klaim ditolak', 'L2.E1.PIUTANG_PRINSIPAL', '(L2.E1.KLAIM_TERHITUNG[r] - L2.E1.KLAIM_DITOLAK[r])', 'L2.E1.KLAIM_TERHITUNG[r]', 'piutang prinsipal tanpa kurang ditolak'),
 ('upah harian dan borongan lupa indeks upah', 'L2.E1.UPAH_VARIABEL', ' * L1.1.IDX_UPAH', '', 'upah variabel lupa indeks upah'),
 ('tarif listrik lupa indeks inflasi', 'L2.E1.POOL_LISTRIK_GERAK', 'JUMLAH_p(L2.E1.JAM_MESIN_P[p]) * L1.1.IDX_INFL', 'JUMLAH_p(L2.E1.JAM_MESIN_P[p])', 'tarif listrik lupa indeks inflasi'),
]
if __name__ == '__main__':
    with open('/home/claude/backtest/OPS-32/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['nama', 'id', 'lama', 'baru'])
        for m in M: w.writerow(m[:4])
    print(len(M), 'mutasi')
