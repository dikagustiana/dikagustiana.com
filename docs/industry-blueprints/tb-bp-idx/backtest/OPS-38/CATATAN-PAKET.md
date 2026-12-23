# CATATAN PAKET OPS-38 (engine E6): workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Usaha pelayaran barang dengan tiga kelas armada: 10 set tug dan tongkang (2 di antaranya unit kelolaan engine), 2 kapal kontainer, dan 4 kapal kargo umum. Ada tiga jenis kontrak:
- kontrak angkut per ton (tarif per ton × muatan efektif);
- sewa berjangka per hari (tarif harian × hari voyage; tarifnya all-in karena bunker tetap ditanggung pemilik, lihat celah 2);
- voyage spot (tarif per ton; seperempat voyage spot kargo umum dilayani kapal carteran masuk).

Kejadian dalam tiga bulan:
- Satu set tug dan tongkang dibeli Februari, dibiayai kredit investasi Rp25 M.
- Satu set kelolaan lama dilepas Maret. Rugi lepasnya Rp2,9 M karena nilai buku per unit dirata-rata dengan unit baru (K-28a, sesuai rancangan).
- Docking dikapitalisasi: tongkang Februari, kargo umum Maret. Saldo docking pembuka diamortisasi selama sisa umurnya.

Hasil per bulan (Januari / Februari / Maret):
- Pendapatan: Rp59,5 M / 44,9 M / 59,8 M.
- Laba bersih: Rp8,0 M / 2,8 M / 4,6 M. Margin kotor positif di semua kelas dan semua bulan.
- Februari sepi karena cuaca: utilisasi armada 0,75, di bawah kapasitas normal 0,80. Faktor serap 0,93 dan beban kapasitas menganggur Rp340 jt.
- Kas berada di Rp35–42 M, di atas saldo minimum Rp15 M. Dividen Rp12 M dibayar Maret.

Masukan ada di `masukan/` dan dibuat oleh `skenario_ops38/tulis_masukan.py`. Lapis umum disalin dari OPS-41. Bagian yang ditulis ulang dan diskalakan ke pelayaran: kanal, register aset (armada lama per kelas kapal), SDM (awak kapal), piutang, pinjaman, dan pajak. Saldo laba pembuka adalah penyeimbang. Skrip memeriksa tiga hal: `tb_awal` berjumlah nol dan selaras dengan `saldo_awal`; tidak ada sel engine yang diisi langsung padahal punya pengisi lapis 3; dan semua ASUMSI lapis khusus terisi. Tidak memakai nama perusahaan, orang, merek, atau kota.

## Input lapis khusus
- **Dihidupkan:** semua 33 baris ASUMSI L3.OPS38. `KELOMPOK_INPUT` diisi lewat atribut anggota (bunker masuk BBM, pelumas masuk PERAWATAN).
  - Docking, off-hire, laytime, dan demurrage ikut dihidupkan.
  - Tarif sewa harian sengaja dikosongkan pada sel per ton. Di Excel, sel ini diuji per sel dengan `KOSONG_SEL`.
  - `KAP_TON` mengikat di satu sel: kargo umum spot memuat 7.200 t, kapasitasnya 7.000 t.
- **Tidak dihidupkan:** empat baris AKTUAL (`TCE_AKTUAL`, `VOYAGE_FAKTUR`, `HARI_KERJA_AKTUAL`, `BBM_NOON`), karena semua bulan berstatus BP. Akibatnya empat CEK lapis khusus berstatus "TIDAK dinilai" dan tidak ditampilkan.
- **Engine yang diisi langsung** (tidak punya pengisi L3):
  - unit kelolaan: harga, umur, sisa umur, unit dilepas, dan hasil lepas unit;
  - `DOCKING_SISA_UMUR`, `SERVIS_KM` (per hari layar), `DARURAT`, klaim pulih, hari klaim;
  - `DISKON_PCT`, `SUBKON_PCT` dan `TARIF_VENDOR`, `UJ_LAYANAN` dan `HARI_KASBON`, `TARIF_TANGANI`, `BEBAN_JUAL_LAIN`;
  - `JAM_ORANG_LAYANAN`, `PREMI_LAYANAN`, `HC_HARIAN`;
  - standar dan harga pelumas, `SELISIH_PAKAI`, `PORSI_ENERGI`;
  - pool dasar, `POOL_VAR_PCT`, dan `KAP_NORMAL`.
- **Tarif pool mengikuti kegiatan:** bengkel Rp150.000 dan utilitas Rp40.000–45.000 per unit-hari siap.
- **Tidak dipakai:** harga input valuta asing, porsi internal, `TAMBAHAN_UNIT`, dan `LUAS_ARMADA`.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan. Sisanya hanya pembulatan Decimal di bawah 1e-15.
- Tidak ada galat, termasuk di pos memo. Hanya ada satu peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir.
- Semua 36 CEK yang dinilai bernilai nol. CEK yang tidak dinilai adalah yang merujuk AKTUAL: empat CEK L3 di atas, `CEK_ARMADA`, `CEK_PAKAI_GL`, `CEK_ASET_UNIT`, `CEK_HARI_UNIT`, dan CEK lapis umum yang biasa.

## Bukti workbook (`model/`)
- `uji_ops38.sh`:
  - LibreOffice 0 galat (2847 rumus);
  - Excel lawan mesin 2742 dari 2742 sel cocok;
  - cek neraca 0 dan jumlah cek 0 di tiap bulan.
- `uji_ubah_ops38.py`: 7 kasus, semua cocok penuh (2742 dari 2742). Enam kasus menyentuh input lapis khusus:
  1. armada dan off-hire;
  2. tarif, demurrage, dan susut;
  3. waktu voyage;
  4. bunker;
  5. docking dan perawatan;
  6. voyage, untuk membuat kapasitas lebih menganggur.

  Kasus ketujuh hanya menyentuh unit kelolaan engine.
- Regresi `uji_ops41.sh` tetap cocok penuh: 2853 dari 2853 sel lawan mesin, 111 dari 111 lawan kunci.
- `susunan_e6.py` dipakai apa adanya, dan tidak ada berkas bersama yang diubah. Paket ini tidak menghidupkan blok engine baru, karena docking sudah disusun di sana.

## Celah registry yang ditemui (tidak diubah)
1. **(baru) Kaki ballast memakan bunker, tetapi tidak memakan waktu kapal.**
   - `HARI_LAYAR` (hanya kaki bermuatan) masuk ke `JARAK_LAYANAN`, dan `BALLAST_PCT` menaikkan `JARAK_TOTAL`, sehingga bunker ikut naik. Tetapi `HARI_VOYAGE`, yang menjadi dasar `LAYANAN_HARI`, `HARI_JALAN`, dan `KAP_LAYANAN`, tidak memuat hari ballast.
   - Bukti, tug dan tongkang Januari: hari layar total 253 terdiri dari 139 hari bermuatan dan 114 hari ballast. Hari voyage 272, unit-hari siap 305. Waktu fisik yang sebenarnya dibutuhkan 272 + 114 = 386 hari, melebihi 305, tetapi `CEK_KAP` tetap 0.
   - Akibatnya utilisasi, kapasitas, TCE per hari, dan faktor serap terlalu optimistis untuk kelas dengan ballast besar.
2. **(baru) Sewa berjangka tetap menanggung bunker.** Konsumsi bunker dihitung per kelas dari seluruh hari layar, tanpa penanda kanal "bunker ditanggung penyewa". Biaya pelabuhan bisa dikosongkan per kanal, tetapi bunker tidak bisa. Contoh: `BBM_VOYAGE` sewa berjangka kontainer Rp0,7 M per voyage. Di skenario ini tarif sewa diisi all-in.
3. **(baru) Laytime kosong dibaca nol.** Untuk sewa berjangka (`JAM_IZIN` kosong), `JAM_LEWAT_LAYTIME` sama dengan seluruh jam pelabuhan: 64 jam untuk tongkang dan 44 jam untuk kontainer. Rupiahnya nol karena tarif demurrage kosong, tetapi baris jam lewat menyesatkan.
4. **(baru, kecil) `PENY_HARI` bergantung pada nama anggota.** Rumusnya menyebut anggota pool `g=penyusutan armada` secara harfiah. Kalau nama anggota itu diganti, rumusnya gagal.
5. Kapal berlayar di hari libur hanya bisa diatur lewat `HARI_LIBUR_OPERASI`, yang diisi per bulan sama dengan `L1.1.HARI_LIBUR`. Kalender engine masih berbasis hari kerja. Ini catatan, bukan galat.
6. Empat CEK lapis khusus hanya bermakna di bulan AKTUAL dan tidak bisa diuji di skenario BP.

## Yang belum selesai
- Kunci hitung tangan OPS-38 belum ada.
- `KEBIJAKAN.md` masih kerangka; sengaja tidak dikerjakan di tugas ini.
- Lembar Ringkasan, Sensitivitas, dan Register Node belum ada.
- Input yang kosong di skenario tidak punya baris di Excel, sehingga tidak bisa diubah dari workbook. Contohnya tarif sewa harian untuk kanal per ton dan `TAMBAHAN_UNIT`.
- Celah 1–3 perlu keputusan pemilik registry.
