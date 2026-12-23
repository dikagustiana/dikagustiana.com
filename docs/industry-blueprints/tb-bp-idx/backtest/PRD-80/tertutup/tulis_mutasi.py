"""Menulis tertutup/MUTASI.csv PRD-80: hanya mutasi yang mengubah angka pada masukan yang ada (alasan per baris di komentar)."""
import csv
M = [
 # Februari: henti turnaround 10 hari -> jam tersedia, umpan, volume
 ('henti turnaround tidak mengurangi jam tersedia', 'L3.PRD80.HENTI_TOTAL', ' + L3.PRD80.HARI_HENTI_TA / L1.1.HARI_KAL', ''),
 # umpan jasa olah 15-25 rb ton tiap bulan
 ('umpan gabungan tanpa dikurangi umpan jasa olah', 'L3.PRD80.UMPAN_OLAH', ' - L3.PRD80.TARGET_LAIN[p=jasa olah umpan pelanggan]', ''),
 # biaya olah lanjut berbeda per produk -> bobot berubah
 ('nilai jual di titik pisah tanpa biaya olah lanjut', 'L3.PRD80.NRV_P', ' - L3.PRD80.BIAYA_LANJUT[p]', ''),
 # tengah dan urea: biaya per unit x (1+margin) > HET
 ('klaim subsidi tanpa margin', 'L3.PRD80.SUBSIDI_TON', 'L2.E3.HPP_UNIT[p] * (L1.0.SATU + L3.PRD80.MARGIN_SUBSIDI[p])', 'L2.E3.HPP_UNIT[p]'),
 ('harga kanal pemerintah tanpa klaim subsidi', 'L3.PRD80.HARGA_PEM', 'L3.PRD80.HET[p] + L3.PRD80.SUBSIDI_TON[p]', 'L3.PRD80.HET[p]'),
 ('koreksi verifikasi atas seluruh harga kanal pemerintah', 'L3.PRD80.KLAIM_PEM', 'L3.PRD80.KOREKSI_VERIF[p] * L3.PRD80.PORSI_SUBSIDI_HARGA[p]', 'L3.PRD80.KOREKSI_VERIF[p]'),
 ('harga komersial tanpa penyesuaian harga', 'L3.PRD80.HARGA_KOM', ' * (L1.0.SATU + L3.PRD80.PENYESUAIAN_HARGA[p])', ''),
 # unit utama: rendemen 0,92 -> unit keluar berbeda dari unit masuk
 ('produk ikutan dari unit keluar tahap', 'L2.E3.IKUTAN_STASIUN', 'L2.E3.INPUT_STASIUN[p,s] * L2.E3.KOEF_IKUTAN', 'L2.E3.OUTPUT_STASIUN[p,s] * L2.E3.KOEF_IKUTAN'),
 ('bahan per unit masuk memakai volume produksi', 'L2.E3.PAKAI_STD', 'L2.E3.INPUT_UNIT[p] * L2.E3.RESEP_MASUK[p,m]', 'L2.E3.VOL_PROD[p] * L2.E3.RESEP_MASUK[p,m]'),
 # olah ulang tengah 0,5% dan berat 1%
 ('olah ulang tidak mengurangi pemakaian umpan', 'L2.E3.PAKAI_STD', ' * (L1.0.SATU - L2.E3.REWORK_PCT[p])', ''),
 # Januari: 496.000 mmbtu minimum penuh > gas diambil; Februari berubah
 ('minimum ambil-atau-bayar tanpa persen kontrak', 'L3.PRD80.KURANG_GAS', ' * L3.PRD80.MIN_GAS_PCT', ''),
 ('bagian hangus memakai porsi yang masih dapat diambil', 'L3.PRD80.HANGUS_TOP', '(L1.0.SATU - L3.PRD80.PORSI_BISA_DIAMBIL)', 'L3.PRD80.PORSI_BISA_DIAMBIL'),
 # revisi 11: hak ambil-atau-bayar sebagai aset operasi (Februari bayar 18 M, Januari dan Maret pemakaian)
 ('pembayaran ambil-atau-bayar juga dihitung sebagai belanja engine', 'L3.PRD80.CAPEX_TOTAL', 'L3.PRD80.KATALIS_PASANG + L3.PRD80.TA_BIAYA_KAP', 'L3.PRD80.KATALIS_PASANG + L3.PRD80.TA_BIAYA_KAP + L3.PRD80.BAYAR_TOP'),
 ('pemakaian dan bagian hangus hak ikut penyusutan engine', 'L3.PRD80.DEPLESI_TOTAL', 'L3.PRD80.AMORT_KAT + L3.PRD80.AMORT_TA', 'L3.PRD80.AMORT_KAT + L3.PRD80.AMORT_TA + L3.PRD80.AMORT_TOP + L3.PRD80.HANGUS_TOP'),
 ('saldo hak bahan tidak dikurangi bagian hangus', 'L2.E3.SALDO_HAK_BAHAN', ' - L2.E3.HANGUS_HAK_BAHAN', ''),
 ('saldo hak bahan tidak masuk aset operasi', 'L2.E3.IF_ASET_OPS_LAIN', ' + L2.E3.SALDO_HAK_BAHAN', ''),
 ('beban hak bahan tidak masuk beban pokok', 'L2.E3.IF_HPP', ' + L2.E3.PAKAI_HAK_BAHAN + L2.E3.HANGUS_HAK_BAHAN', ''),
 ('pembayaran hak bahan tidak masuk dasar PPN masukan', 'L2.E3.IF_DASAR_PPN_MASUKAN', ' + L2.E3.BAYAR_HAK_BAHAN', ''),
 # revisi 11: bobot atas umpan masuk unit (rendemen 0,92 x 0,997 -> volume produksi berbeda dari umpan masuk)
 ('jumlah umpan gabungan memakai volume produksi', 'L3.PRD80.INPUT_GABUNG', 'L2.E3.INPUT_UNIT[p]', 'L2.E3.VOL_PROD[p]'),
 ('nilai jual relatif atas volume produksi', 'L3.PRD80.S_RSV', 'L2.E3.INPUT_UNIT[p]', 'L2.E3.VOL_PROD[p]'),
 # revisi 11: gas bakar tanpa indeks (inflasi terisi)
 ('gas bakar tetap diindeks inflasi', 'L3.PRD80.HARGA_GAS_BAKAR', ' / L1.1.IDX_INFL', ''),
 # revisi 11: dasar akun BIAYA_DISERAP
 ('biaya konversi diserap tanpa energi', 'L2.E3.BIAYA_KONVERSI', ' + L2.E3.ENERGI[p]', ''),
 # Februari: katalis baru 45 M
 ('amortisasi katalis tanpa katalis baru', 'L3.PRD80.AMORT_KAT', ' + L3.PRD80.KATALIS_PASANG', ''),
 ('inspeksi lama dihapus tidak dibebankan', 'L3.PRD80.DEPLESI_TOTAL', ' + L3.PRD80.TA_HAPUS_SISA', ''),
 ('perawatan turnaround dibebankan tidak masuk pool pemeliharaan', 'L3.PRD80.PEML_MESIN_TOTAL', ' + L3.PRD80.TA_BIAYA_BEBAN', ''),
 ('penambahan provisi tanpa dibagi sisa bulan', 'L3.PRD80.PROVISI_BULAN', ' / L3.PRD80.SISA_BULAN_ARO', ''),
 ('gas bakar unit pupuk memakai porsi unit utama', 'L3.PRD80.ENERGI_GAS_PUPUK_P', '(L1.0.SATU - L3.PRD80.PORSI_UTAMA[p])', 'L3.PRD80.PORSI_UTAMA[p]'),
 ('harga gas bakar tanpa kurs', 'L3.PRD80.HARGA_GAS_BAKAR', ' * L1.1.KURS', ''),
 ('bagian mengikuti kegiatan tidak masuk overhead per produk', 'L2.E3.OVH_PRODUK', ' + L2.E3.OVH_GERAK[p]', ''),
 # Januari utilisasi 0,883 > 0,85
 ('faktor serap tanpa batas satu', 'L2.E3.FAKTOR_SERAP', 'MIN(L1.0.SATU, L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL)', 'L2.E3.UTIL_PENENTU / L2.E3.KAP_NORMAL'),
 ('beban aset engine tidak masuk beban pokok', 'L2.E3.IF_HPP', ' + L2.E3.DEPLESI_ASET_LAIN', ''),
 ('beban penjualan produk ikutan tidak masuk beban penjualan', 'L2.E3.IF_BEBAN_JUAL_ENGINE', ' + JUMLAH_b(L2.E3.BEBAN_JUAL_IKUTAN[b])', ''),
 ('akresi provisi tidak masuk beban keuangan', 'L2.E3.IF_BEBAN_KEUANGAN', 'L2.E3.AKRESI_LAIN + ', ''),
]
w = csv.writer(open('/home/claude/backtest/PRD-80/tertutup/MUTASI.csv', 'w', newline='', encoding='utf-8'), lineterminator='\n')
w.writerow(['nama', 'id', 'lama', 'baru']); w.writerows(M)
print(len(M), 'mutasi')
