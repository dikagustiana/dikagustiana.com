# CATATAN PAKET OPS-32 (engine E1) — workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Jaringan toko elektronik dan gadget dengan satu gudang pusat. Empat kelompok barang (ponsel, televisi dan audio, peralatan rumah tangga, komputer dan aksesoris) dibeli dari dua distributor. Kanal = cara bayar: tunai dan kartu, cicilan lewat perusahaan pembiayaan, cicilan kartu bank. Toko juga menjual tiga jasa (servis berbayar, garansi tambahan, pemasangan dan aksesoris) dengan teknisi sendiri. Delapan toko; toko kesembilan buka Februari (perlengkapan toko baru dan sewa toko baru). Ponsel turun harga 200 rb sejak Februari karena model baru (harga beli ikut turun; price protection 150 rb hanya Februari); televisi turun 300 rb Maret, ditutup penuh price protection; komputer generasi lama turun 400 rb tanpa price protection sejak Desember. Maret permintaan per toko turun.
Pendapatan sekitar Rp9,64 M (Jan), 9,82 M (Feb), 8,56 M (Mar); laba kotor sekitar 14–15%; laba bersih 311, 317, 155 juta. Kas akhir 2,63 / 5,53 / 3,36 M (kas minimum 1,5 M; rekening koran 100 juta dilunasi Januari). Tanpa nama perusahaan, orang, merek, atau kota.

Masukan: `masukan/` dibuat `skenario_ops32/tulis_masukan.py`. Lapis umum disalin dari OPS-31 lalu disesuaikan (HC penjualan 66, DSO per kanal 2/14/5, CKPN pembiayaan, semua kanal kena PPN, DPO 30, kas minimum, promosi, sewa kantor, `ruang pamer` menjadi `toko baru`, aset `perlengkapan toko baru` bertujuan JUAL, utang SDM kelompok JUAL, utang lain, akrual, PPN). Saldo laba pembuka adalah penyeimbang; `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip; semua saldo pembuka bilangan bulat).

## Input lapis khusus
- Dihidupkan: semua 28 baris ASUMSI L3.OPS32 (jumlah toko, unit per toko per model dan kanal, harga daftar, diskon, waktu tunggu, siklus, hari pengaman dan tambahan, rusak dan kurang terima, selisih opname, porsi umur lama, penurunan harga, price protection, capai target, tarif rabat, insentif, hari tagih, attach rate, tarif paket, jam teknisi, jam teknisi per bulan, suku cadang, unit servis garansi, ongkos kirim servis, MDR, subsidi cicilan, uang muka).
- Sel yang sengaja kosong: MDR kanal pembiayaan, subsidi kanal tunai, uang muka selain kanal pembiayaan, diskon kanal pembiayaan, price protection dan penurunan harga peralatan rumah tangga.
- `UANG_MUKA_PCT` hanya dipakai `TAGIHAN_LEASING` (analisis), jadi tidak mengubah angka laporan (lihat celah 4).
- Tidak dihidupkan: empat baris AKTUAL (`STOK_OPNAME`, `RABAT_DITERIMA`, `TAGIHAN_LEASING_BUKU`, `HPP_SN_BUKU`); mesin mengosongkan AKTUAL di bulan BP. Akibatnya `CEK_ARUS_STOK`, `CEK_RABAT`, `CEK_TAGIHAN_LEASING`, `CEK_HPP_SN` bukan nol tetapi "TIDAK dinilai" di `keluaran/cek.csv`; keempatnya tidak ditampilkan di workbook.
- Engine yang diisi langsung (tanpa pengisi L3): pemenuhan, promo, retur dan layak jual, seluruh blok pengantaran, kapasitas dan jam per unit, ruang, kapasitas normal, harga beli (`HARGA_LOKAL`), ongkos masuk, hapus, porsi prinsipal, klaim rusak, klaim ditolak, uang muka prinsipal, pembiayaan persediaan, luas produk, tarif borongan, pool gudang.
- Kapasitas menganggur: utilisasi penentu (ambil dan kemas) 0,867 / 0,981 / 0,800, kapasitas normal 0,85, sehingga faktor serap 1 / 1 / 0,941 dan kapasitas menganggur Maret Rp6,86 juta. Tarif pool mengikuti jam alat diisi untuk listrik, air, dan pemeliharaan alat.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (sisa pembulatan Decimal di bawah 1e-17).
- Galat: tidak ada, termasuk di pos memo. `galat.csv` hanya satu peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir (K-03).
- Semua CEK yang dinilai bernilai nol (sisa di bawah 1e-17). CEK tidak dinilai: empat CEK AKTUAL di atas, plus `CEK_PERS_GL`, `CEK_ALOKASI`, `CEK_PENY`, `CEK_PENY_TUJUAN`, `CEK_SDM_BERSAMA`, `CEK_BUNGA_KAPITAL`, `CEK_TB`, `CEK_NERACA` (merujuk AKTUAL; `CEK_PENY` 9–14 jt seperti di OPS-30, `CEK_PERS_GL` sebesar saldo persediaan, sisanya nol). Di workbook cek neraca dan semua cek hitungan nol.

## Bukti workbook (`model/`)
- `uji_ops32.sh`: LibreOffice 0 galat (3410 rumus); Excel lawan mesin 3330 dari 3330 sel cocok; cek neraca 0 dan jumlah cek 0 tiap bulan.
- `uji_ubah_ops32.py`: 7 kasus, semua cocok penuh 3330/3330; 5 kasus menyentuh input lapis khusus (toko dan harga; stok dan penurunan harga; prinsipal dan price protection; jasa dan garansi; MDR, subsidi, uang muka), 1 engine, 1 skenario.
- `susunan_e1.py` diubah kecil (kompatibel): blok `JASA PENDUKUNG` (`PDPT_JASA`, `HPP_JASA`) dan `GARANSI DAN SERVIS` (`BEBAN_GARANSI`) di sheet Penjualan, serta `VOL_JASA`, `TARIF_JASA`, `BIAYA_JASA_UNIT`, `GARANSI_PCT` di blok Asumsi PENJUALAN. Blok kosong tidak tampil, jadi paket E1 lain tidak berubah.
- Regresi: `uji_ops31.sh` tetap cocok penuh (2307/2307 lawan mesin, 111/111 lawan kunci); `uji_ops30.sh` juga tetap 3312/3312.

## Celah registry yang ditemui (tidak diubah)
1. `BIAYA_TEKNISI_JASA` membagi seluruh `L1.9.BIAYA_SDM[k=JUAL]` ke lini jasa, padahal kelompok JUAL juga memuat `HC_DASAR` (66 pramuniaga). Bukti Jan: jumlah tiga `BIAYA_TEKNISI_JASA` = 471.007.693 = `BIAYA_SDM[k=JUAL]`, sedangkan teknisi hanya 4,69 dari 70,69 orang. Akibatnya `MARGIN_PAKET` servis dan pemasangan negatif (-100 jt, -250 jt) dan `MARGIN_TRANSAKSI` tertekan. Pos memo; workbook mengikuti mesin. (Pola sama dengan celah 2 OPS-30.)
2. `NRV_MODEL_LAMA` mengurangkan `PP_DITERIMA_UNIT` bulan yang sama. Price protection adalah arus sekali (`PP_RP` = stok awal x PP), sedangkan penurunan harga adalah keadaan yang bertahan. Bulan sesudah PP diterima, penyisihan naik lagi seolah kompensasi tidak ada: NRV ponsel 2,1% (Feb) lalu 8,3% (Mar), penyisihan ponsel 3,38 jt lalu 10,37 jt. Masuk laporan (beban penurunan nilai).
3. Penyisihan = saldo x `PORSI_UMUR_LAMA` x NRV%: penurunan harga hanya dikenakan pada porsi stok berumur, sedangkan `EKSPOSUR_MODEL_LAMA` memakai seluruh stok. Maret: eksposur 228 jt lawan penyisihan 21,8 jt. Dua konsep (umur stok dan penurunan harga) tercampur.
4. `TAGIHAN_LEASING` dihitung untuk semua kanal, termasuk tunai dan kartu (Jan 4,46 M), sebagai arus bulan tanpa PPN, padahal berlabel piutang pembiayaan (F7). Tidak punya `masuk_ke`, sehingga `UANG_MUKA_PCT` tidak memengaruhi piutang di neraca (`L1.14.PIUTANG` dari DSO). Di workbook diberi label "analisis, bukan saldo neraca".
5. `UNIT_SERVIS_GARANSI` adalah jumlah unit per bulan, bukan per unit terjual: skenario volume tidak menggerakkan beban garansi. `GARANSI_DARI_SERVIS` membagi dengan pendapatan produk hanya untuk dikalikan kembali di engine; produk tanpa pendapatan akan membagi nol.
6. `HC_TEKNISI` pecahan (4,33–4,91 orang) masuk `HC_KHUSUS[k=JUAL]`, sehingga teknisi digaji dengan gaji pokok kelompok penjualan; tidak ada tarif upah teknisi sendiri.
7. `SUBSIDI_CICILAN` bertanda MEMO dan fsli "Analisis", padahal mengisi `BEBAN_JUAL_LAIN` (beban penjualan nyata, F9).
8. Empat baris CEK lapis khusus hanya bermakna di bulan AKTUAL; di skenario BP tidak bisa diuji.

## Yang belum selesai
- Kunci hitung tangan OPS-32 (pola `backtest/OPS-31`): belum ada.
- `KEBIJAKAN.md` paket ini masih kerangka (bagian B–E belum ditulis; sengaja tidak dikerjakan di tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-32 belum ada.
- Workbook menampilkan hanya input yang terisi; sel kosong di skenario (mis. MDR kanal pembiayaan, penurunan harga peralatan rumah tangga) tidak punya baris di Excel, sehingga tidak bisa diubah dari workbook.
