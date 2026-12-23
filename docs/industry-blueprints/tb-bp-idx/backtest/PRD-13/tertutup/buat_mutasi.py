"""Daftar mutasi PRD-13 (nama, id, lama, baru, bendera hitung_tangan) dan penulis tertutup/MUTASI.csv."""
import csv
M = [
 ('retur dihitung dari pendapatan kotor bukan setelah potongan', 'L2.E1.RETUR', '(L2.E1.PDPT_KOTOR[p,c] - L2.E1.DISKON[p,c] - L2.E1.PROMO[p,c]) * ', 'L2.E1.PDPT_KOTOR[p,c] * ', 'retur dari pendapatan kotor'),
 ('biaya saluran dari pendapatan kotor bukan neto', 'L2.E1.BIAYA_SALURAN', 'L2.E1.PDPT_NETO[p,c]', 'L2.E1.PDPT_KOTOR[p,c]', 'biaya saluran dari pendapatan kotor'),
 ('trip memakai hitungan yang lebih kecil', 'L2.E1.TRIP', 'MAKS(JIKA(L2.E1.DROP_TRIP', 'MIN(JIKA(L2.E1.DROP_TRIP', 'trip memakai yang lebih kecil'),
 ('jasa angkut pihak ketiga untuk seluruh unit kanal', 'L2.E1.BIAYA_ANGKUT', ' * (L1.0.SATU - L2.E1.PORSI_SENDIRI[c])', '', 'jasa angkut untuk seluruh unit'),
 ('target stok memakai penjualan bulan itu bukan bulan berikut', 'L2.E1.STOK_TARGET', 'BERIKUT(L2.E1.VOL_JUAL_P[p])', 'L2.E1.VOL_JUAL_P[p]', 'target memakai penjualan bulan itu'),
 ('kebutuhan beli lupa retur layak kembali ke stok', 'L2.E1.KEBUTUHAN', 'L2.E1.VOL_JUAL_P[p] - L2.E1.UNIT_RETUR_LAYAK[p] + ', 'L2.E1.VOL_JUAL_P[p] + ', 'kebutuhan lupa retur layak'),
 ('faktor terima lupa susut proses', 'L2.E1.FAKTOR_TERIMA', ' * (L1.0.SATU - L2.E1.SUSUT_PROSES_PCT[p])', '', 'faktor terima lupa susut proses'),
 ('nilai pembelian ikut memuat biaya proses (ganda dengan kapitalisasi proses)', 'L2.E1.BELI_RP', '(L2.E1.HARGA_BELI[p] - L2.E1.BIAYA_PROSES_UNIT[p])', 'L2.E1.HARGA_BELI[p]', 'nilai pembelian termasuk biaya proses'),
 ('biaya proses dikapitalisasi dari unit layak bukan unit dibeli', 'L2.E1.PROSES_KAP', 'L2.E1.BELI_UNIT[p]', 'L2.E1.TERIMA_LAYAK[p]', 'proses dikapitalisasi dari unit layak'),
 ('klaim saat terima ikut menagih biaya proses sendiri', 'L2.E1.KLAIM_TERIMA_RP', '(L2.E1.HARGA_BELI[p] - L2.E1.BIAYA_PROSES_UNIT[p])', 'L2.E1.HARGA_BELI[p]', 'klaim terima termasuk biaya proses'),
 ('biaya rata-rata lupa biaya proses dikapitalisasi', 'L2.E1.HPP_UNIT', 'L2.E1.BELI_RP[p] + L2.E1.PROSES_KAP[p]', 'L2.E1.BELI_RP[p]', 'hpp unit lupa biaya proses'),
 ('biaya rata-rata dibagi unit dibeli bukan unit layak', 'L2.E1.HPP_UNIT', '/ (AWAL(L2.E1.STOK_UNIT[p]) + L2.E1.TERIMA_LAYAK[p])', '/ (AWAL(L2.E1.STOK_UNIT[p]) + L2.E1.BELI_UNIT[p])', 'biaya rata-rata dibagi unit dibeli'),
 ('beban pokok barang tidak dikurangi unit retur', 'L2.E1.HPP_BARANG', '(L2.E1.VOL_JUAL_P[p] - L2.E1.UNIT_RETUR[p])', 'L2.E1.VOL_JUAL_P[p]', 'beban pokok tidak dikurangi retur'),
 ('tarif listrik lupa indeks inflasi', 'L2.E1.POOL_LISTRIK_GERAK', 'JUMLAH_p(L2.E1.JAM_MESIN_P[p]) * L1.1.IDX_INFL', 'JUMLAH_p(L2.E1.JAM_MESIN_P[p])', 'tarif listrik lupa indeks inflasi'),
 ('bagian bertarif listrik dibagi ke produk menurut jam orang', 'L2.E1.OVH_GERAK', 'L2.E1.POOL_LISTRIK_GERAK * L2.E1.JAM_MESIN_P[p] / JUMLAH_p(L2.E1.JAM_MESIN_P[p])', 'L2.E1.POOL_LISTRIK_GERAK * L2.E1.JAM_ORANG_P[p] / JUMLAH_p(L2.E1.JAM_ORANG_P[p])', 'listrik bertarif dibagi menurut jam orang'),
 ('faktor serap tanpa batas atas satu', 'L2.E1.FAKTOR_SERAP', 'MIN(L1.0.SATU, MAKS(L2.E1.UTIL_PENENTU, L2.E1.UTIL_RUANG) / L2.E1.KAP_NORMAL)', 'MAKS(L2.E1.UTIL_PENENTU, L2.E1.UTIL_RUANG) / L2.E1.KAP_NORMAL', 'faktor serap tanpa batas satu'),
 ('harga harian dibagi faktor setara kering (kadar air dihitung dua kali)', 'L3.PRD13.HARGA_BELI_BASAH', '* L3.PRD13.HARGA_HARIAN_KG[p]', '* L3.PRD13.HARGA_HARIAN_KG[p] / L3.PRD13.FAKTOR_KERING[p]', 'harga harian dibagi faktor kering'),
 ('harga harian dibayar penuh di atas porsi kontrak', 'L3.PRD13.HARGA_BELI_BASAH', '(L1.0.SATU - L3.PRD13.PORSI_KONTRAK[p]) * ', '', 'harga harian tanpa porsi'),
 ('kg calon benih lupa porsi lolos sertifikasi', 'L3.PRD13.KG_CALON_BENIH', 'L3.PRD13.TARGET_PRODUKSI[p] * L3.PRD13.LOLOS_SERT[p]', 'L3.PRD13.TARGET_PRODUKSI[p]', 'calon benih lupa lolos sertifikasi'),
 ('rendemen proses lupa rendemen sortasi', 'L3.PRD13.RENDEMEN_PROSES', ' * L3.PRD13.RENDEMEN_SORTASI[p]', '', 'rendemen lupa sortasi'),
 ('porsi stok berisiko lupa porsi gagal uji kecambah', 'L3.PRD13.PORSI_BERISIKO', ' + L3.PRD13.PORSI_GAGAL_UJI[p]', '', 'porsi berisiko lupa gagal uji'),
 ('uang muka penangkar lupa nilai benih sumber', 'L3.PRD13.UANG_MUKA_PENANGKAR', ' + L3.PRD13.BENIH_SUMBER_KG[r] * L3.PRD13.HARGA_BENIH_SUMBER[r]', '', 'uang muka penangkar lupa benih sumber'),
 ('biaya masuk lupa ongkos pindah antar-gudang', 'L3.PRD13.KEMASAN_ANGKUT_KG', ' + L3.PRD13.ANGKUT_PINDAH_KG[p]', '', 'biaya masuk lupa angkut pindah'),
]
if __name__ == '__main__':
    with open('/home/claude/backtest/PRD-13/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['nama', 'id', 'lama', 'baru'])
        for m in M: w.writerow(m[:4])
    print(len(M), 'mutasi')
