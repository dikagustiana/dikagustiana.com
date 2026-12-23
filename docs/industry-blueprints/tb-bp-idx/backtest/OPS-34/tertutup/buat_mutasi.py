"""Daftar mutasi OPS-34 (nama, id, lama, baru, bendera hitung_tangan) dan penulis tertutup/MUTASI.csv."""
import csv
M = [
 ('retur dihitung dari pendapatan kotor bukan setelah potongan dan promo', 'L2.E1.RETUR', '(L2.E1.PDPT_KOTOR[p,c] - L2.E1.DISKON[p,c] - L2.E1.PROMO[p,c]) * ', 'L2.E1.PDPT_KOTOR[p,c] * ', 'retur dari pendapatan kotor'),
 ('promo dihitung dari pendapatan kotor bukan setelah potongan', 'L2.E1.PROMO', '(L2.E1.PDPT_KOTOR[p,c] - L2.E1.DISKON[p,c]) * ', 'L2.E1.PDPT_KOTOR[p,c] * ', 'promo dari pendapatan kotor'),
 ('biaya saluran dari pendapatan kotor bukan neto', 'L2.E1.BIAYA_SALURAN', 'L2.E1.PDPT_NETO[p,c]', 'L2.E1.PDPT_KOTOR[p,c]', 'biaya saluran dari pendapatan kotor'),
 ('beban garansi dari pendapatan kotor bukan neto', 'L2.E1.BEBAN_GARANSI', 'L2.E1.PDPT_NETO[p,c]', 'L2.E1.PDPT_KOTOR[p,c]', 'garansi dari pendapatan kotor'),
 ('trip memakai hitungan yang lebih kecil', 'L2.E1.TRIP', 'MAKS(JIKA(L2.E1.DROP_TRIP', 'MIN(JIKA(L2.E1.DROP_TRIP', 'trip memakai yang lebih kecil'),
 ('jasa angkut pihak ketiga untuk seluruh unit kanal', 'L2.E1.BIAYA_ANGKUT', ' * (L1.0.SATU - L2.E1.PORSI_SENDIRI[c])', '', 'jasa angkut untuk seluruh unit'),
 ('bahan habis pakai bengkel lupa indeks inflasi', 'L2.E1.HPP_JASA', ' * L1.1.IDX_INFL', '', 'bahan bengkel lupa indeks inflasi'),
 ('target stok memakai penjualan bulan itu bukan bulan berikut', 'L2.E1.STOK_TARGET', 'BERIKUT(L2.E1.VOL_JUAL_P[p])', 'L2.E1.VOL_JUAL_P[p]', 'target memakai penjualan bulan itu'),
 ('harga beli lupa biaya masuk PDI rekondisi BBN', 'L2.E1.HARGA_BELI', ' + L2.E1.BIAYA_MASUK_UNIT[p]', '', 'harga beli lupa biaya masuk'),
 ('biaya rata-rata lupa mengurangi rabat pembelian', 'L2.E1.HPP_UNIT', ' - L2.E1.RABAT_BELI_RP[p] - L2.E1.PP_RP[p]) / ', ' - L2.E1.PP_RP[p]) / ', 'biaya rata-rata lupa rabat'),
 ('beban pokok barang tidak dikurangi unit retur', 'L2.E1.HPP_BARANG', '(L2.E1.VOL_JUAL_P[p] - L2.E1.UNIT_RETUR[p])', 'L2.E1.VOL_JUAL_P[p]', 'beban pokok tidak dikurangi retur'),
 ('faktor serap tanpa batas atas satu', 'L2.E1.FAKTOR_SERAP', 'MIN(L1.0.SATU, MAKS(L2.E1.UTIL_PENENTU, L2.E1.UTIL_RUANG) / L2.E1.KAP_NORMAL)', 'MAKS(L2.E1.UTIL_PENENTU, L2.E1.UTIL_RUANG) / L2.E1.KAP_NORMAL', 'faktor serap tanpa batas satu'),
 ('piutang prinsipal tidak dikurangi klaim ditolak', 'L2.E1.PIUTANG_PRINSIPAL', '(L2.E1.KLAIM_TERHITUNG[r] - L2.E1.KLAIM_DITOLAK[r])', 'L2.E1.KLAIM_TERHITUNG[r]', 'piutang prinsipal tidak dikurangi klaim ditolak'),
 ('bunga wholesale dari saldo akhir bulan itu', 'L2.E1.BUNGA_PEMBIAYAAN', 'AWAL(L2.E1.SALDO_PEMBIAYAAN)', 'L2.E1.SALDO_PEMBIAYAAN', 'bunga stok dari saldo akhir'),
 ('volume faktur lupa konversi SPK', 'L3.OPS34.VOLUME_FAKTUR', ' * L3.OPS34.KONVERSI_SPK[p,c]', '', 'volume lupa konversi SPK'),
 ('selisih BBN memakai BBN aktual penuh', 'L3.OPS34.SELISIH_BBN_UNIT', ' - L3.OPS34.BBN_DALAM_OTR_UNIT[p]', '', 'BBN aktual dikapitalisasi penuh'),
 ('biaya masuk lupa rekondisi unit bekas', 'L3.OPS34.BIAYA_MASUK_TOTAL', ' + L3.OPS34.REKONDISI_UNIT[p]', '', 'biaya masuk lupa rekondisi'),
 ('jam jasa terjual memakai hari kerja bukan hari kalender', 'L3.OPS34.TERJUAL_JASA', 'L1.1.HARI_KAL', 'L1.1.HARI_KERJA', 'jam jasa memakai hari kerja'),
 ('jumlah mekanik dari jam terjual bukan jam hadir', 'L3.OPS34.HC_MEKANIK', 'JUMLAH_v(L3.OPS34.KAPASITAS_JASA[v])', 'JUMLAH_v(L3.OPS34.TERJUAL_JASA[v])', 'mekanik dari jam terjual'),
 ('persen rabat lupa pencapaian target', 'L3.OPS34.RABAT_PCT', 'L3.OPS34.CAPAI_TARGET[r] * ', '', 'rabat lupa pencapaian target'),
 ('hari pengaman lupa hari stok tambahan', 'L3.OPS34.PENGAMAN_TOTAL', ' + L3.OPS34.HARI_STOK_TAMBAH[p]', '', 'pengaman lupa hari tambahan'),
 ('PPN keluaran tanpa pendapatan jasa bengkel dan refund', 'L1.13.PPN_KELUARAN', ' + L2.IF.PDPT_SAMPINGAN', '', 'PPN keluaran tanpa jasa'),
]
if __name__ == '__main__':
    with open('/home/claude/backtest/OPS-34/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['nama', 'id', 'lama', 'baru'])
        for m in M: w.writerow(m[:4])
    print(len(M), 'mutasi')
