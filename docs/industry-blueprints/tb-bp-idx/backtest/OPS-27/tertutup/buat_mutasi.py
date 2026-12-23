"""Daftar mutasi OPS-27 (nama, id, lama, baru, bendera hitung_tangan) dan penulis tertutup/MUTASI.csv."""
import csv
M = [
 ('retur dihitung dari pendapatan kotor bukan setelah potongan dan promo', 'L2.E1.RETUR', '(L2.E1.PDPT_KOTOR[p,c] - L2.E1.DISKON[p,c] - L2.E1.PROMO[p,c]) * ', 'L2.E1.PDPT_KOTOR[p,c] * ', 'retur dari pendapatan kotor'),
 ('promo dihitung dari pendapatan kotor bukan setelah potongan', 'L2.E1.PROMO', '(L2.E1.PDPT_KOTOR[p,c] - L2.E1.DISKON[p,c]) * ', 'L2.E1.PDPT_KOTOR[p,c] * ', 'promo dari pendapatan kotor'),
 ('biaya saluran dari pendapatan kotor bukan neto', 'L2.E1.BIAYA_SALURAN', 'L2.E1.PDPT_NETO[p,c]', 'L2.E1.PDPT_KOTOR[p,c]', 'biaya saluran dari pendapatan kotor'),
 ('trip memakai hitungan yang lebih kecil', 'L2.E1.TRIP', 'MAKS(JIKA(L2.E1.DROP_TRIP', 'MIN(JIKA(L2.E1.DROP_TRIP', 'trip memakai yang lebih kecil'),
 ('jasa angkut pihak ketiga untuk seluruh unit kanal', 'L2.E1.BIAYA_ANGKUT', ' * (L1.0.SATU - L2.E1.PORSI_SENDIRI[c])', '', 'jasa angkut untuk seluruh unit'),
 ('BBM armada lupa indeks inflasi', 'L2.E1.BIAYA_BBM', ' * L1.1.IDX_INFL * (L1.0.SATU + L1.17.SKEN_ENERGI)', ' * (L1.0.SATU + L1.17.SKEN_ENERGI)', 'BBM lupa indeks inflasi'),
 ('target stok memakai penjualan bulan itu bukan bulan berikut', 'L2.E1.STOK_TARGET', 'BERIKUT(L2.E1.VOL_JUAL_P[p])', 'L2.E1.VOL_JUAL_P[p]', 'target memakai penjualan bulan itu'),
 ('kebutuhan beli lupa retur layak kembali ke stok', 'L2.E1.KEBUTUHAN', 'L2.E1.VOL_JUAL_P[p] - L2.E1.UNIT_RETUR_LAYAK[p] + ', 'L2.E1.VOL_JUAL_P[p] + ', 'kebutuhan lupa retur layak'),
 ('harga perolehan lupa ongkos kirim masuk', 'L2.E1.HARGA_BELI', ' + L2.E1.ONGKOS_MASUK[p]', '', 'harga beli lupa ongkos masuk'),
 ('biaya rata-rata dibagi unit dibeli bukan unit layak', 'L2.E1.HPP_UNIT', '/ (AWAL(L2.E1.STOK_UNIT[p]) + L2.E1.TERIMA_LAYAK[p])', '/ (AWAL(L2.E1.STOK_UNIT[p]) + L2.E1.BELI_UNIT[p])', 'biaya rata-rata dibagi unit dibeli'),
 ('biaya rata-rata lupa mengurangi rabat pembelian', 'L2.E1.HPP_UNIT', ' - L2.E1.RABAT_BELI_RP[p] - L2.E1.PP_RP[p]) / ', ' - L2.E1.PP_RP[p]) / ', 'biaya rata-rata lupa rabat'),
 ('beban pokok barang tidak dikurangi unit retur', 'L2.E1.HPP_BARANG', '(L2.E1.VOL_JUAL_P[p] - L2.E1.UNIT_RETUR[p])', 'L2.E1.VOL_JUAL_P[p]', 'beban pokok tidak dikurangi retur'),
 ('faktor serap tanpa batas atas satu', 'L2.E1.FAKTOR_SERAP', 'MIN(L1.0.SATU, MAKS(L2.E1.UTIL_PENENTU, L2.E1.UTIL_RUANG) / L2.E1.KAP_NORMAL)', 'MAKS(L2.E1.UTIL_PENENTU, L2.E1.UTIL_RUANG) / L2.E1.KAP_NORMAL', 'faktor serap tanpa batas satu'),
 ('bagian bertarif listrik dibagi ke produk menurut jam orang', 'L2.E1.OVH_GERAK', 'L2.E1.POOL_LISTRIK_GERAK * L2.E1.JAM_MESIN_P[p] / JUMLAH_p(L2.E1.JAM_MESIN_P[p])', 'L2.E1.POOL_LISTRIK_GERAK * L2.E1.JAM_ORANG_P[p] / JUMLAH_p(L2.E1.JAM_ORANG_P[p])', 'listrik bertarif dibagi menurut jam orang'),
 ('insentif prinsipal dari unit terjual setelah retur', 'L2.E1.INSENTIF_RP', 'L2.E1.VOL_JUAL_P[p] * ', '(L2.E1.VOL_JUAL_P[p] - L2.E1.UNIT_RETUR[p]) * ', 'insentif dari unit neto retur'),
 ('piutang prinsipal tidak dikurangi klaim ditolak', 'L2.E1.PIUTANG_PRINSIPAL', '(L2.E1.KLAIM_TERHITUNG[r] - L2.E1.KLAIM_DITOLAK[r])', 'L2.E1.KLAIM_TERHITUNG[r]', 'piutang prinsipal tidak dikurangi klaim ditolak'),
 ('bunga pembiayaan persediaan dari saldo akhir bulan itu', 'L2.E1.BUNGA_PEMBIAYAAN', 'AWAL(L2.E1.SALDO_PEMBIAYAAN)', 'L2.E1.SALDO_PEMBIAYAAN', 'bunga stok dari saldo akhir'),
 ('pemenuhan lupa porsi pesanan ditahan kredit', 'L3.OPS27.PEMENUHAN_GABUNG', ' * (L1.0.SATU - L3.OPS27.PORSI_TAHAN_KREDIT[c])', '', 'pemenuhan lupa pesanan tertahan'),
 ('tingkat retur lupa alasan kelebihan stok pelanggan', 'L3.OPS27.RETUR_TOTAL', ' + L3.OPS27.RETUR_ALASAN_3[p,c]', '', 'retur lupa alasan kelebihan stok'),
 ('tarif jasa angkut per kg dipakai sebagai tarif per unit', 'L3.OPS27.TARIF_ANGKUT_UNIT', 'L3.OPS27.TARIF_KG_ANGKUT[c] * L3.OPS27.BERAT_RATA[c]', 'L3.OPS27.TARIF_KG_ANGKUT[c]', 'tarif angkut per kg dipakai per unit'),
 ('jam awak per unit lupa jam per trip', 'L3.OPS27.JAM_AWAK_UNIT', 'L2.E1.TRIP[c] * L3.OPS27.JAM_TRIP[c]', 'L2.E1.TRIP[c]', 'jam awak lupa jam per trip'),
 ('jam awak per unit dibagi unit terkirim bukan unit berbobot muat dan kirim', 'L3.OPS27.JAM_AWAK_UNIT', ' / JUMLAH_p(L2.E1.UNIT_AKTIVITAS[p,s=muat dan kirim])', ' / JUMLAH_c(L2.E1.UNIT_KANAL[c])', 'jam awak dibagi unit terkirim'),
 ('persen rabat lupa pencapaian target', 'L3.OPS27.RABAT_PCT', 'L3.OPS27.CAPAI_TARGET[r] * ', '', 'rabat lupa pencapaian target'),
 ('hari pengaman lupa hari stok tambahan', 'L3.OPS27.PENGAMAN_TOTAL', ' + L3.OPS27.HARI_STOK_TAMBAH[p]', '', 'pengaman lupa hari tambahan'),
 ('selisih terima lupa unit kurang saat terima', 'L3.OPS27.SELISIH_TERIMA', ' + L3.OPS27.KURANG_TERIMA_PCT[p]', '', 'selisih terima lupa kurang terima'),
]
if __name__ == '__main__':
    with open('/home/claude/backtest/OPS-27/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['nama', 'id', 'lama', 'baru'])
        for m in M: w.writerow(m[:4])
    print(len(M), 'mutasi')
