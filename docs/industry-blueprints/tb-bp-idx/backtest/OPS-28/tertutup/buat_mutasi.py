"""Daftar mutasi OPS-28 (nama, id, lama, baru, bendera hitung_tangan) dan penulis tertutup/MUTASI.csv."""
import csv
M = [
 ('pesanan dari kunjungan lupa effective call', 'L3.OPS28.PESANAN_DARI_CALL', ' * L3.OPS28.EFFECTIVE_CALL[c]', '', 'pesanan lupa effective call'),
 ('pemenuhan mengabaikan unit tidak terkirim', 'L3.OPS28.PEMENUHAN_KIRIM', 'L1.0.SATU - L3.OPS28.TIDAK_TERKIRIM_PCT[p,c]', 'L1.0.SATU', 'pemenuhan abaikan tidak terkirim'),
 ('tingkat retur lupa alasan kelebihan stok pelanggan', 'L3.OPS28.RETUR_TOTAL', ' + L3.OPS28.RETUR_ALASAN_3[p,c]', '', 'retur lupa alasan kelebihan stok'),
 ('retur dihitung dari pendapatan kotor bukan setelah potongan dan promo', 'L2.E1.RETUR', '(L2.E1.PDPT_KOTOR[p,c] - L2.E1.DISKON[p,c] - L2.E1.PROMO[p,c]) * ', 'L2.E1.PDPT_KOTOR[p,c] * ', 'retur dari pendapatan kotor'),
 ('biaya saluran dari pendapatan kotor bukan neto', 'L2.E1.BIAYA_SALURAN', 'L2.E1.PDPT_NETO[p,c]', 'L2.E1.PDPT_KOTOR[p,c]', 'biaya saluran dari pendapatan kotor'),
 ('trip memakai hitungan yang lebih kecil', 'L2.E1.TRIP', 'MAKS(JIKA(L2.E1.DROP_TRIP', 'MIN(JIKA(L2.E1.DROP_TRIP', 'trip memakai yang lebih kecil'),
 ('trip titik antar tanpa porsi armada sendiri', 'L2.E1.TRIP', 'L2.E1.DROP[c] * L2.E1.PORSI_SENDIRI[c] / L2.E1.DROP_TRIP[c]', 'L2.E1.DROP[c] / L2.E1.DROP_TRIP[c]', 'trip titik antar tanpa porsi armada sendiri'),
 ('BBM armada lupa indeks inflasi', 'L2.E1.BIAYA_BBM', ' * L1.1.IDX_INFL', '', 'BBM lupa indeks inflasi'),
 ('jasa angkut pihak ketiga untuk seluruh unit kanal', 'L2.E1.BIAYA_ANGKUT', ' * (L1.0.SATU - L2.E1.PORSI_SENDIRI[c])', '', 'jasa angkut untuk seluruh unit'),
 ('jam awak per unit lupa jam per trip', 'L3.OPS28.JAM_AWAK_UNIT', 'L2.E1.TRIP[c] * L3.OPS28.JAM_TRIP[c]', 'L2.E1.TRIP[c]', 'jam awak lupa jam per trip'),
 ('jam awak per unit dibagi unit terkirim bukan unit berbobot muat dan kirim', 'L3.OPS28.JAM_AWAK_UNIT', ' / JUMLAH_p(L2.E1.UNIT_AKTIVITAS[p,s=muat dan kirim])', ' / JUMLAH_c(L2.E1.UNIT_KANAL[c])', 'jam awak dibagi unit terkirim'),
 ('salesman tidak masuk jumlah orang penjualan', 'L3.OPS28.HC_SALESMAN_TOTAL', 'JUMLAH_c(L3.OPS28.JUMLAH_SALESMAN[c])', 'L1.0.NOL', 'salesman tidak masuk headcount'),
 ('target stok memakai penjualan bulan itu bukan bulan berikut', 'L2.E1.STOK_TARGET', 'BERIKUT(L2.E1.VOL_JUAL_P[p])', 'L2.E1.VOL_JUAL_P[p]', 'target memakai penjualan bulan itu'),
 ('hari pengaman lupa hari stok tambahan', 'L3.OPS28.PENGAMAN_TOTAL', ' + L3.OPS28.HARI_STOK_TAMBAH[p]', '', 'pengaman lupa stok tambahan'),
 ('kebutuhan beli lupa retur layak kembali ke stok', 'L2.E1.KEBUTUHAN', 'L2.E1.VOL_JUAL_P[p] - L2.E1.UNIT_RETUR_LAYAK[p] + ', 'L2.E1.VOL_JUAL_P[p] + ', 'kebutuhan lupa retur layak'),
 ('selisih terima lupa unit kurang terima', 'L3.OPS28.SELISIH_TERIMA', ' + L3.OPS28.KURANG_TERIMA_PCT[p]', '', 'selisih terima lupa kurang terima'),
 ('harga perolehan lupa ongkos masuk', 'L2.E1.HARGA_BELI', ' + L2.E1.ONGKOS_MASUK[p]', '', 'harga beli lupa ongkos masuk'),
 ('persen rabat tanpa pencapaian target', 'L3.OPS28.RABAT_PCT', 'L3.OPS28.CAPAI_TARGET[r] * ', '', 'rabat tanpa pencapaian target'),
 ('beban pokok barang tidak dikurangi unit retur', 'L2.E1.HPP_BARANG', '(L2.E1.VOL_JUAL_P[p] - L2.E1.UNIT_RETUR[p])', 'L2.E1.VOL_JUAL_P[p]', 'beban pokok tidak dikurangi retur'),
 ('insentif prinsipal dari unit dibeli bukan unit terjual', 'L2.E1.INSENTIF_RP', 'L2.E1.VOL_JUAL_P[p]', 'L2.E1.BELI_UNIT[p]', 'insentif dari unit dibeli'),
 ('klaim barang rusak dari beban susut bukan barang rusak retur', 'L2.E1.KLAIM_BARANG', 'L2.E1.RUSAK_RETUR[p]', 'L2.E1.SUSUT_RP[p]', 'klaim barang dari susut bukan rusak'),
 ('piutang prinsipal tidak dikurangi klaim ditolak', 'L2.E1.PIUTANG_PRINSIPAL', '(L2.E1.KLAIM_TERHITUNG[r] - L2.E1.KLAIM_DITOLAK[r])', 'L2.E1.KLAIM_TERHITUNG[r]', 'piutang prinsipal tanpa kurang ditolak'),
 ('upah harian dan borongan lupa indeks upah', 'L2.E1.UPAH_VARIABEL', ' * L1.1.IDX_UPAH', '', 'upah variabel lupa indeks upah'),
 ('tarif listrik lupa indeks inflasi', 'L2.E1.POOL_LISTRIK_GERAK', 'JUMLAH_p(L2.E1.JAM_MESIN_P[p]) * L1.1.IDX_INFL', 'JUMLAH_p(L2.E1.JAM_MESIN_P[p])', 'tarif listrik lupa indeks inflasi'),
]
if __name__ == '__main__':
    with open('/home/claude/backtest/OPS-28/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['nama', 'id', 'lama', 'baru'])
        for m in M: w.writerow(m[:4])
    print(len(M), 'mutasi')
