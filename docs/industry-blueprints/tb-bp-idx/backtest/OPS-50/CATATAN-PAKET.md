# CATATAN PAKET OPS-50 (engine E8) — workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Laboratorium pengujian dan kalibrasi terakreditasi: uji air dan lingkungan, uji pangan dan pakan, uji mikrobiologi, kalibrasi alat, dan pemeriksaan klinik rujukan. Satuan jual = parameter uji. Pelanggan: kontrak korporasi, pelanggan per order, instansi pemerintah, klinik mitra. Tenaga: analis laboratorium, petugas sampling, penyelia mutu (47 orang langsung + 4 harian). Instrumen: kromatograf gas, kromatograf cair, spektrometer serapan atom, spektrometer plasma, inkubator mikrobiologi. Bahan: reagen kimia, standar acuan, gas instrumen, kolom dan filter. Pemeriksaan klinik bukan objek PPN, sehingga porsi kena PPN klinik mitra 20%.
Pendapatan Rp2,13 M (Jan), 1,74 M (Feb), 2,41 M (Mar); laba kotor 0,79 / 0,46 / 0,94 M; laba bersih 348 / 79 / 431 jt. Kas akhir 2,19 / 2,23 / 1,00 M (Maret: dividen 400 jt, kas dijaga di minimum 1 M dengan rekening koran 12 jt). Tanpa nama perusahaan, orang, merek, atau kota.

Masukan: `masukan/` dibuat `skenario_ops50/tulis_masukan.py`. Lapis umum disalin dari masukan OPS-54 (baris L1 tanpa kanal; register aset, sewa, pinjaman, pajak, dividen sama); SDM langsung (47 orang, gaji 6,5 jt) dan tarif harian ditulis ulang; baris berkanal (DSO, CKPN, PPN, komisi, listing) ditulis baru. Saldo laba pembuka adalah penyeimbang (Rp736,94 jt); `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip). Skrip juga memeriksa bahwa tidak ada sel engine yang diisi langsung padahal diisi lapis khusus lewat `masuk_ke`.

## Input lapis khusus
- Dihidupkan: semua 26 baris ASUMSI L3.OPS50 (sampel masuk, parameter per sampel, tolak sampel, order ditolak, harga per parameter, diskon kontrak, sampel per order, km per order, jam sampling per order, biaya per km, sampel dan QC per batch, ulang batch dan ulang hasil, jam verifikasi, jam preparasi, jam run analis, jam run instrumen, jam kalibrasi dan henti instrumen, reagen per sampel, standar per parameter, injeksi, gas per injeksi, kolom per injeksi, kedaluwarsa reagen).
- Sel yang sengaja kosong: kombinasi lini × pelanggan yang tidak dilayani (mis. klinik × korporasi); injeksi, gas, dan kolom untuk mikrobiologi dan kalibrasi (tidak memakai kromatografi); jam run instrumen untuk kalibrasi.
- Tidak dihidupkan: 5 baris AKTUAL (stok reagen menurut kartu, nilai LHU terbit, order selesai, order terbit, order tepat waktu). Semua bulan BP, sehingga 5 CEK lapis khusus berstatus "TIDAK dinilai" dan tidak ditampilkan.
- Engine diisi langsung (tanpa pengisi L3): porsi peran, jam shift, absen, lembur, harian; unit dan jam operasi instrumen; uji ulang tanpa tagihan (air × korporasi); potongan SLA (air × instansi, klinik × klinik mitra); porsi tunggu kalibrasi; porsi dinas ditagih; hari belum tagih; uang muka kontrak; beban jual tender; subkontrak; uji profisiensi (biaya lain); harga beli dan hari stok bahan; uang muka dinas; kapitalisasi pengembangan metode; pool dan tarif pool.
- Kapasitas: Februari utilisasi penentu 0,805 < kapasitas normal 0,85 → faktor serap 0,947, kapasitas menganggur Rp16,65 jt (tenaga menganggur 128,5 jt). Maret analis di 1,029 jam tersedia (tertutup lembur, `CEK_JAM` 0) dan 450 parameter ditolak (nilai Rp60,1 jt); Januari 40 parameter klinik ditolak. Tarif pool mengikuti kegiatan diisi untuk ketiganya (pemeliharaan alat dan utilitas per jam alat, kendaraan per jam orang).

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (sisa Decimal ≤ 2e-18). Satu peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir (K-03).
- Galat hanya di pos memo `L3.OPS50.BIAYA_INJEKSI` untuk mikrobiologi dan kalibrasi (6 sel; pembagi injeksi nol, celah dikenal "pembagi tanpa penjaga di pos memo"). Baris ini tidak tampil di workbook untuk dua lini itu.
- Semua CEK engine, lapis umum, dan lapis khusus yang dinilai bernilai nol. CEK lain merujuk AKTUAL (tidak dinilai).

## Bukti workbook (`model/`)
- `uji_ops50.sh`: LibreOffice 0 galat (3731 rumus); Excel lawan mesin 3468 dari 3468 sel cocok; cek neraca 0 dan jumlah cek 0 tiap bulan.
- `uji_ubah_ops50.py`: 7 kasus, semua cocok penuh (3468/3468); 6 kasus didominasi input lapis khusus, kasus ke-7 engine dan lapis umum.
- Regresi `uji_ops54.sh` di akhir: 2391/2391 lawan mesin, 111/111 lawan kunci.
- Berkas bersama: tidak ada yang diubah; `susunan_e8.py` dipakai apa adanya (paket ini tidak menghidupkan blok engine baru).

## Celah registry yang ditemui (tidak diubah)
1. **Baru.** Pembagi tanpa penjaga di jalur `masuk_ke` (bukan memo): `KM_PER_PARAM` dan `JAM_SAMPLING_PARAM` (÷ sampel per order × parameter per sampel), `PORSI_QC` (÷ sampel per batch), `JAM_ANALIS_PARAM` dan `REAGEN_PER_PARAM` (÷ parameter per sampel), `HENTI_PCT` (÷ unit × jam operasi × hari kerja). Satu lini atau instrumen yang dibiarkan kosong membuat laporan galat. Bukti: menghapus `SAMPEL_PER_ORDER` kalibrasi alat saja → `CEK_NERACA` dan `LABA_BERSIH` GALAT ketiga bulan (783 sel galat). Skenario ini mengisi semua lini.
2. **Baru.** Sampel QC hanya menambah jam (`QC_PCT`), tidak menambah reagen dan jam instrumen; di laboratorium sampel QC ikut dianalisis. Biaya bahan dan beban alat terlalu kecil.
3. **Baru.** Jam sampling dan verifikasi masuk `JAM_UNIT`, sehingga `ULANG_PCT` dan `QC_PCT` juga menambah jam petugas sampling; pengulangan analisis tidak memerlukan sampling ulang.
4. **Baru.** `PENY_JAM_RUN` dan `PENY_SAMPEL` memakai seluruh penyusutan tujuan PABRIK (termasuk kendaraan dan hak guna gedung), bukan hanya instrumen; label "penyusutan instrumen" melebihi isinya (pos memo dan F4).
5. **Baru.** `ORDER_TOLAK` berlabel "order" tetapi bersatuan parameter (mengisi `TOLAK_UNIT`); `NILAI_TOLAK` konsisten dengan parameter, labelnya menyesatkan.
6. **Baru (lapis umum).** Porsi kena PPN hanya per kanal; klinik mitra membeli pemeriksaan klinik (bukan objek PPN) dan uji mikrobiologi (objek PPN) sekaligus, sehingga porsi 20% adalah taksiran campuran.
7. Dikenal: pembagi tanpa penjaga di pos memo (`BIAYA_INJEKSI`); cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat bagi nol.

## Yang belum selesai
- Kunci hitung tangan OPS-50: belum ada.
- `KEBIJAKAN.md` paket ini masih kerangka (sengaja tidak dikerjakan di tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-50 belum ada.
- Workbook hanya menampilkan baris yang terisi; sel lini × pelanggan yang kosong tidak punya baris di Excel.
