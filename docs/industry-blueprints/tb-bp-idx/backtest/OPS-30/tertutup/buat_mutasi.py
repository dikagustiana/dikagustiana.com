"""Daftar mutasi OPS-30 (nama, id, lama, baru, bendera hitung_tangan) dan penulis tertutup/MUTASI.csv."""
import csv
M = [
 ('permintaan toko lupa hari buka', 'L3.OPS30.PESANAN_DARI_STRUK', ' * L3.OPS30.HARI_BUKA[c]', '', 'pesanan lupa hari buka'),
 ('pemenuhan toko mengabaikan rak kosong', 'L3.OPS30.PEMENUHAN_TOKO', ' * (L1.0.SATU - L3.OPS30.RAK_KOSONG_PCT[c])', '', 'pemenuhan abaikan rak kosong'),
 ('promo rak dari pendapatan kotor bukan setelah potongan', 'L2.E1.PROMO', '(L2.E1.PDPT_KOTOR[p,c] - L2.E1.DISKON[p,c]) * ', 'L2.E1.PDPT_KOTOR[p,c] * ', 'promo dari pendapatan kotor'),
 ('retur dihitung dari pendapatan kotor bukan setelah potongan dan promo', 'L2.E1.RETUR', '(L2.E1.PDPT_KOTOR[p,c] - L2.E1.DISKON[p,c] - L2.E1.PROMO[p,c]) * ', 'L2.E1.PDPT_KOTOR[p,c] * ', 'retur dari pendapatan kotor'),
 ('biaya saluran dari pendapatan kotor bukan neto', 'L2.E1.BIAYA_SALURAN', 'L2.E1.PDPT_NETO[p,c]', 'L2.E1.PDPT_KOTOR[p,c]', 'biaya saluran dari pendapatan kotor'),
 ('trip memakai hitungan yang lebih kecil', 'L2.E1.TRIP', 'MAKS(JIKA(L2.E1.DROP_TRIP', 'MIN(JIKA(L2.E1.DROP_TRIP', 'trip memakai yang lebih kecil'),
 ('BBM armada lupa indeks inflasi', 'L2.E1.BIAYA_BBM', ' * L1.1.IDX_INFL', '', 'BBM lupa indeks inflasi'),
 ('jasa angkut pihak ketiga untuk seluruh unit kanal', 'L2.E1.BIAYA_ANGKUT', ' * (L1.0.SATU - L2.E1.PORSI_SENDIRI[c])', '', 'jasa angkut untuk seluruh unit'),
 ('jam awak per unit lupa jam per trip', 'L3.OPS30.JAM_AWAK_UNIT', 'L2.E1.TRIP[c] * L3.OPS30.JAM_TRIP[c]', 'L2.E1.TRIP[c]', 'jam awak lupa jam per trip'),
 ('karyawan toko tidak dikalikan jumlah toko', 'L3.OPS30.HC_TOKO_TOTAL', 'L3.OPS30.JUMLAH_TOKO[c] * L3.OPS30.KARYAWAN_TOKO[c]', 'L3.OPS30.KARYAWAN_TOKO[c]', 'hc toko tanpa jumlah toko'),
 ('listrik dasar pool tanpa listrik pusat distribusi', 'L3.OPS30.LISTRIK_TOKO_TOTAL', ' + L3.OPS30.LISTRIK_DC', '', 'listrik dasar tanpa listrik DC'),
 ('target stok memakai penjualan bulan itu bukan bulan berikut', 'L2.E1.STOK_TARGET', 'BERIKUT(L2.E1.VOL_JUAL_P[p])', 'L2.E1.VOL_JUAL_P[p]', 'target memakai penjualan bulan itu'),
 ('hari pengaman lupa hari stok tambahan', 'L3.OPS30.PENGAMAN_TOTAL', ' + L3.OPS30.HARI_STOK_TAMBAH[p]', '', 'pengaman lupa stok tambahan'),
 ('selisih terima lupa unit kurang terima', 'L3.OPS30.SELISIH_TERIMA', ' + L3.OPS30.KURANG_TERIMA_PCT[p]', '', 'selisih terima lupa kurang terima'),
 ('faktor terima mengabaikan susut trimming', 'L2.E1.FAKTOR_TERIMA', ' * (L1.0.SATU - L2.E1.SUSUT_PROSES_PCT[p])', '', 'faktor terima abaikan trimming'),
 ('harga beli per unit tanpa berat per unit', 'L3.OPS30.HARGA_BELI_KG', 'L3.OPS30.HARGA_PER_KG[p] * L3.OPS30.KG_PER_UNIT[p]', 'L3.OPS30.HARGA_PER_KG[p]', 'harga beli tanpa berat per unit'),
 ('harga perolehan lupa ongkos masuk', 'L2.E1.HARGA_BELI', ' + L2.E1.ONGKOS_MASUK[p]', '', 'harga beli lupa ongkos masuk'),
 ('persen rabat tanpa pencapaian target', 'L3.OPS30.RABAT_PCT', 'L3.OPS30.CAPAI_TARGET[r] * ', '', 'rabat tanpa pencapaian target'),
 ('beban pokok barang tidak dikurangi unit retur', 'L2.E1.HPP_BARANG', '(L2.E1.VOL_JUAL_P[p] - L2.E1.UNIT_RETUR[p])', 'L2.E1.VOL_JUAL_P[p]', 'beban pokok tidak dikurangi retur'),
 ('piutang pemasok tidak dikurangi klaim ditolak', 'L2.E1.PIUTANG_PRINSIPAL', '(L2.E1.KLAIM_TERHITUNG[r] - L2.E1.KLAIM_DITOLAK[r])', 'L2.E1.KLAIM_TERHITUNG[r]', 'piutang prinsipal tanpa kurang ditolak'),
 ('upah harian dan borongan lupa indeks upah', 'L2.E1.UPAH_VARIABEL', ' * L1.1.IDX_UPAH', '', 'upah variabel lupa indeks upah'),
 ('tarif listrik lupa indeks inflasi', 'L2.E1.POOL_LISTRIK_GERAK', 'JUMLAH_p(L2.E1.JAM_MESIN_P[p]) * L1.1.IDX_INFL', 'JUMLAH_p(L2.E1.JAM_MESIN_P[p])', 'tarif listrik lupa indeks inflasi'),
]
if __name__ == '__main__':
    with open('/home/claude/backtest/OPS-30/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['nama', 'id', 'lama', 'baru'])
        for m in M: w.writerow(m[:4])
    print(len(M), 'mutasi')
