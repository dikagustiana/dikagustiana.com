# CATATAN PAKET OPS-48 (engine E5) — workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Hotel 120 kamar dengan 4 ruang pertemuan (2 sesi per hari). Kanal: langsung, OTA (komisi 15%), korporat. Layanan: restoran (cover per kamar terjual), banquet (pax per sesi), minibar dan laundry. Bahan: amenities dan linen, bahan makanan dan minuman, suku cadang perbaikan; energi listrik, air, gas. Pajak daerah 10% dan service charge 5% ditagih atas kamar dan sewa ruang, disetor bulan berikutnya. Jasa hotel bukan objek PPN: porsi kena PPN dan porsi PPN masukan dikreditkan diisi nol.
Pendapatan sekitar Rp3,65 M (Jan), 2,52 M (Feb), 4,74 M (Mar); laba bersih 1,14 M, 0,44 M, 1,78 M. Kas akhir 1,58 M, 2,00 M, 1,50 M; rekening koran lunas di Januari dan ditarik 1,02 M di Maret untuk dividen 2 M (kas dijaga di minimum 1,5 M). Tanpa nama perusahaan, orang, merek, atau kota.

Masukan: `masukan/` dibuat `skenario_ops48/tulis_masukan.py`. Lapis umum disalin dari masukan OPS-40 (baris tanpa kanal); nama aset dan sewa diganti, besaran SDM, beban umum, register aset, pinjaman, pajak, dan dividen ditulis ulang sesuai skala hotel. Saldo laba pembuka adalah penyeimbang; `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip, termasuk akun `K5_UTANG_PUNGUT`).

## Input lapis khusus
- Dihidupkan: semua 34 baris ASUMSI L3.OPS48 (kamar fisik, hari out of order, putaran, malam diminta, tarif BAR, diskon posting, no-show dan porsi ditagih, porsi jaminan, porsi dan masa uang muka, PB1, service charge, kamar per attendant, jam shift, amenities dan harganya, minibar dan tarifnya, cover dan average check, pax dan harga per pax, resep cover dan pax, harga bahan F&B, listrik/air/gas per kamar dan harganya, suku cadang dan harganya).
- Sel yang sengaja kosong: ruang pertemuan × OTA (tidak dijual lewat OTA), diskon ruang × langsung, uang muka OTA, harga banquet OTA, hari out of order ruang pertemuan (ruang ditutup 3 hari di Februari lewat `L2.E5.HARI_TUTUP`).
- Tidak dihidupkan: 4 baris AKTUAL (hari OOO front office, kamar terisi housekeeping, ADR night audit, opname bahan). Semua bulan BP, sehingga 4 CEK lapis khusus berstatus "TIDAK dinilai" dan tidak ditampilkan di workbook.
- Engine diisi langsung (tanpa pengisi L3): hari tutup ruang, basis upah, luas, jam alat per unit, jam orang per hari, HC harian, DIO bahan, gas per cover dan per pax (`ENERGI_UNIT_Q`), hari belum bernota, beban jual korporat, porsi bersama, pool overhead.
- Kapasitas: Februari okupansi gabungan 62%, faktor serap 0,889, kapasitas menganggur Rp71,3 jt. Maret kamar penuh, 211 kamar-malam ditolak. Tarif pool mengikuti kegiatan diisi untuk listrik dan pemeliharaan (per jam alat) dan air (per malam atau sesi terjual).

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (sisa pembulatan Decimal 1e-17). Tidak ada galat. Satu peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir (K-03).
- `tb_rekon.csv`: beda hanya di `UTANG_PPH` sebesar PPh 25 kumulatif (pola sama dengan OPS-40 dan OPS-43, kontrak §9); `K5_UTANG_PUNGUT` beda 0.
- Semua CEK engine dan lapis umum yang dinilai bernilai nol (mutasi bahan sisa 1e-20). CEK lapis khusus: semuanya merujuk AKTUAL, tidak dinilai.

## Bukti workbook (`model/`)
- `uji_ops48.sh`: LibreOffice 0 galat (2408 rumus); Excel lawan mesin 1980 dari 1980 sel cocok; cek neraca 0 dan jumlah cek hitungan 0 tiap bulan (peringatan batas operasi Mar = 211 kamar-malam ditolak).
- `uji_ubah_ops48.py`: 7 kasus, semua cocok penuh; 6 kasus seluruhnya input lapis khusus, kasus ke-7 engine dan skenario.
- Berkas bersama diubah: `susunan_e5.py` — blok pungutan pihak ketiga (isian `PUNGUT_PCT`, blok Penjualan PUNGUT/SETOR_PUNGUT/SALDO_PUNGUT, saldo awal `SALDO_PUNGUT`, liabilitas `L1.90.N_PUNGUT` di `LIAB_LAIN`, dan suku itu di `REKON_LIAB`). Baris bernilai nol tidak tampil, jadi paket E5 lain tidak berubah: regresi `uji_ops40.sh` 2187/2187 lawan mesin dan 114/114 lawan kunci; `uji_ops43.sh` 1962/1962.

## Celah registry yang ditemui (tidak diubah)
1. `L2.E5.PUNGUT` berdasar pendapatan kapasitas saja (kamar dan sewa ruang). Restoran, banquet, minibar dan laundry tidak dikenai pajak daerah dan service charge, padahal di hotel biasanya kena.
2. Pungutan tidak masuk `IF_DASAR_PIUTANG`: model menganggapnya diterima tunai saat ditagih walau korporat dan OTA bertermin 45 dan 30 hari. Piutang city ledger terlalu kecil, kas terlalu besar.
3. Service charge diperlakukan sebagai pungutan pihak ketiga yang disetor bulan berikutnya; di praktik dibagikan ke karyawan. Akunnya perlu diputuskan.
4. `JAMINAN_KEMBALI = JAMINAN_TERIMA - NOSHOW_TAGIH`, sehingga `SALDO_DEPOSIT` tidak pernah bergerak dari saldo pembuka. Bila `PORSI_JAMINAN` < `NOSHOW_PCT × NOSHOW_TAGIH_PCT`, deposit kembali menjadi negatif tanpa cek.
5. No-show: malam no-show tidak mengurangi malam terjual, sehingga pendapatan kamar penuh tetap diakui dan tagihan no-show ditambahkan lagi sebagai pendapatan lain (berpotensi dihitung dua kali).
6. Komisi kanal lewat `L1.8.KOMISI` = `PDPT_NETO[c] × KOMISI_PCT`, termasuk F&B dan minibar tamu OTA; catatan registry menyebut komisi atas kamar. Pos F7 (`F_AMENITI_KOMISI`) dan `BIAYA_OPS_KAMAR` memasukkan komisi ke beban pokok, padahal laporan membukukannya di beban penjualan.
7. `JAM_ORANG_KAMAR = JAM_SHIFT / KAMAR_PER_ATTENDANT[t]`: tipe yang kosong menjadi bagi nol. Registry tidak menyatakan isian ini wajib untuk ruang pertemuan.
8. Lapis umum: tidak ada jalur PPN masukan yang tidak dapat dikreditkan ke beban. Dengan porsi PPN masukan nol, PPN atas pembelian hilang dari model.
9. Engine (sama dengan OPS-43): `OKUPANSI_TOTAL` dan basis pool air menjumlah kamar-malam dan sesi, sehingga faktor serap didominasi kamar.

## Yang belum selesai
- Kunci hitung tangan OPS-48: belum ada.
- `KEBIJAKAN.md` paket ini masih kerangka (bagian B–E belum ditulis; sengaja tidak dikerjakan di tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-48 belum ada.
- Workbook menampilkan hanya input yang terisi; sel yang kosong di skenario (mis. tarif ruang × OTA) tidak punya baris di Excel.
