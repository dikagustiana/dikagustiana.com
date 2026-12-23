"""Daftar mutasi (nama, id, lama, baru). Nama = bendera yang ditiru hitung_tangan.hitung(M). Menulis MUTASI.csv bila dijalankan."""
import csv
A, B = 'L2.E1.', 'L2.E12.'
M = [
 ('promo ritel dari pendapatan kotor', A + 'PROMO', '(L2.E1.PDPT_KOTOR[p,c] - L2.E1.DISKON[p,c])', 'L2.E1.PDPT_KOTOR[p,c]'),
 ('beban jasa pendukung tanpa indeks inflasi', A + 'HPP_JASA', ' * L1.1.IDX_INFL', ''),
 ('trip memakai hitungan yang lebih kecil', A + 'TRIP', 'MAKS(JIKA(L2.E1.DROP_TRIP[c]', 'MIN(JIKA(L2.E1.DROP_TRIP[c]'),
 ('target stok ritel memakai penjualan bulan itu', A + 'STOK_TARGET', 'BERIKUT(L2.E1.VOL_JUAL_P[p])', 'L2.E1.VOL_JUAL_P[p]'),
 ('kebutuhan beli lupa retur layak', A + 'KEBUTUHAN', ' - L2.E1.UNIT_RETUR_LAYAK[p]', ''),
 ('harga impor lupa bea masuk', A + 'HARGA_BELI', ' * (L1.0.SATU + L2.E1.BEA_PCT[p])', ''),
 ('beban pokok ritel tidak dikurangi unit retur', A + 'HPP_BARANG', '(L2.E1.VOL_JUAL_P[p] - L2.E1.UNIT_RETUR[p])', 'L2.E1.VOL_JUAL_P[p]'),
 ('bunga pembiayaan dari saldo bulan itu', A + 'BUNGA_PEMBIAYAAN', 'AWAL(L2.E1.SALDO_PEMBIAYAAN)', 'L2.E1.SALDO_PEMBIAYAAN'),
 ('jam lini memakai hari kalender', A + 'JAM_TERSEDIA', 'L1.1.HARI_KERJA', 'L1.1.HARI_KAL'),
 ('listrik mengikuti kegiatan ikut nilai pool ritel', A + 'POOL_NILAI', 'L2.E1.POOL_LISTRIK_POKOK', 'L2.E1.POOL_LISTRIK'),
 ('komisi batal tidak mengurangi pendapatan', B + 'PDPT_SEBELUM_PROMO', ' - L2.E12.KOMISI_BATAL[c]', ''),
 ('voucher pembeli mengurangi pendapatan di kanal merchant', B + 'ELIGIBLE', 'L2.E12.PROMO_PENGGUNA[c: L2.E12.PELANGGAN_KONTRAK=PENGGUNA]', 'L2.E12.PROMO_PENGGUNA[c]'),
 ('target dana titipan tidak dikurangi komisi', B + 'SETOR_T', '(L2.E12.TERIMA_T[c] - L2.E12.KOMISI_T[c]) * L2.E12.HARI_TITIP[c]', 'L2.E12.TERIMA_T[c] * L2.E12.HARI_TITIP[c]'),
 ('kas dibatasi tidak dikurangi refund dibayar', B + 'KAS_DIBATASI_E', ' - L2.E12.REFUND_BAYAR[c]', ''),
 ('saldo iklan dari penjualan bulan itu', B + 'UM_PELANGGAN', 'BERIKUT(L2.E12.GTV_P_TUNAI[c])', 'L2.E12.GTV_P_TUNAI[c]'),
 ('saldo iklan memuat bagian yang dijual kredit', B + 'GTV_P_TUNAI', ' * (L1.0.SATU - L2.E12.PORSI_KREDIT[c])', ''),
 ('biaya penayangan atas seluruh tayang terjual', B + 'BIAYA_TUR', 'L2.E12.UNIT_PAKAI[c]', 'L2.E12.VOL_P[c]'),
 ('utang biaya langsung tanpa PPN', B + 'UTANG_BIAYA', ' * (L1.0.SATU + L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN)', ''),
 ('dasar PPN iklan tanpa eliminasi internal', B + 'IF_DASAR_PPN', ' * (L1.0.SATU - L2.E12.PORSI_INTERNAL[c])', ''),
 ('PPN piutang tanpa porsi kredit', B + 'PPN_PIUTANG', ' * L2.E12.PORSI_KREDIT[c]', ''),
 ('PPN piutang dari nilai tagihan penuh', B + 'PPN_PIUTANG', 'L2.E12.IF_DASAR_PPN[c] * L2.E12.PORSI_KREDIT[c]', 'L2.E12.TAGIH_KREDIT[c]'),
 ('piutang tanpa PPN di dalam tagihan kredit', B + 'IF_DASAR_PIUTANG', ' + L2.E12.PPN_PIUTANG[c]', ''),
 ('tarif pusat layanan dikali pesanan', B + 'POOL_PUSAT_LAYANAN_GERAK', 'JUMLAH_c(L2.E12.JAM_PROSES[c])', 'JUMLAH_c(L2.E12.VOL_JUAL_BP[c])'),
 ('jam layanan tersedia tanpa porsi bersama', B + 'JAM_TERSEDIA', 'L1.9.HC[k=LANGSUNG] * L2.E12.PORSI_BERSAMA', 'L1.9.HC[k=LANGSUNG]'),
 ('beban promo dianggap ber-PPN dan berutang', B + 'IF_BEBAN_JUAL_NONKAS', 'JUMLAH_c(L2.E12.BEBAN_PROMO[c])', 'L1.0.NOL'),
 ('penjualan internal tidak dieliminasi dari beban pokok', 'L1.15.HPP', ' - L2.IF.PDPT_INTERNAL', ''),
 ('utang usaha tidak dikurangi penjualan internal', 'L1.14.UTANG_BAHAN', ' - L2.IF.PDPT_INTERNAL', ''),
 ('pendapatan jasa pendukung tidak kena PPN', 'L1.13.PPN_KELUARAN', ' + L2.IF.PDPT_SAMPINGAN', ''),
]
if __name__ == '__main__':
    w = csv.writer(open('/home/claude/backtest/OPS-70/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
    w.writerow(['nama', 'id', 'lama', 'baru']); w.writerows(M); print(len(M), 'mutasi')
