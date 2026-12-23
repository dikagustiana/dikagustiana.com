# Revisi 11 kebijakan PRD-59

Status: USULAN. Jenis paket: `penuh` (masukan, angka laporan, dan akun TB berubah). Berkas ini boleh dibaca penyusun kunci. Kalimat lengkapnya ada di `KEBIJAKAN.md`; nomor yang tidak disebut di sini tidak berubah.

## 1. Masukan yang berubah

| Berkas | Dulu | Sekarang |
|---|---|---|
| `masukan/isian.csv` | `L3.PRD59.SISA_UMUR_JALAN` satu baris untuk semua bulan: 90 | tiga baris: 2027-01 = 90, 2027-02 = 89, 2027-03 = 88 |

`saldo_awal.csv`, `tb_awal.csv`, `anggota.csv`, dan `periode.csv` tidak berubah.
Tiga input baru di `DAFTAR-INPUT.csv` (pembayaran, pemakaian, dan bagian hangus hak ambil-atau-bayar bahan) dan satu saldo baru di `POS-SALDO.csv` (saldo hak itu) tidak diisi, jadi nol.

## 2. K-nn yang mengubah angka
- **K-17b (jalan hutan).** Sisa umur termasuk bulan berjalan dan berkurang satu tiap bulan. Bagi (saldo awal + belanja bulan itu) dengan angka yang diisi untuk bulan itu; jangan dikurangi satu lagi. Januari tidak berubah; deplesi Februari dan Maret naik.

Yang ikut berubah di Februari dan Maret karena K-17b: saldo jalan hutan, beban pokok, laba kotor, laba usaha, laba sebelum pajak, penyusutan total, PPh dan utang PPh, laba bersih, saldo laba, liabilitas modal kerja, jumlah aset, jumlah liabilitas, dan ekuitas. EBITDA, kas, arus kas, PPN, piutang, persediaan, dan aset biologis tidak berubah.

## 3. K-nn yang kalimatnya berubah tanpa mengubah angka
- **K-34 dan K-134.** Menamai "biaya konversi": di pabrik upah langsung + energi proses + overhead per produk; di kebun upah langsung + overhead per kohort. Biaya produksi dan biaya kohort tetap sama. Angka biaya konversi dipakai akun TB baru.
- **K-17, K-81, K-95, dan tabel K-143.** Menyebut hak ambil-atau-bayar bahan, yang kosong di masukan ini. Bila diisi, haknya aset operasi, pembayarannya masuk dasar PPN masukan, dan pemakaian serta bagian hangusnya beban pokok.

## 4. Bagian O
- **O.1:** definisi `L3.PRD59.PENY_JALAN` memakai sisa umur per bulan. Daftar `POS-RINCI.csv` tidak berubah (40 pos).
- **O.2, akun baru `BIAYA_DISERAP`:** pengurang beban, saldo kredit (ditulis negatif), kumulatif sejak Januari. Isinya minus dari jumlah:
  1. upah langsung per produk pabrik (K-33), kedua produk;
  2. energi proses per produk (K-28), kedua produk;
  3. overhead per produk pabrik (K-32), kedua produk;
  4. upah langsung per kohort kebun (K-133), ketiga kohort;
  5. overhead per kohort kebun (K-132), ketiga kohort.

  Tidak termasuk bahan, pupuk, bibit, beban kapasitas menganggur, pungutan, dan deplesi jalan. Tidak dikurangi kredit produk ikutan.
- **O.2, akun baru bernilai nol:** `K3_HAK_BAHAN` (aset) dan `K3_BEBAN_HAK_BAHAN` (beban).
- **O.2, akun lama yang angkanya berubah karena K-17b (Februari dan Maret):** `K3_DEPLESI`, `K3_ASET_ENGINE`, `PAJAK_KINI`, `UTANG_PPH`, `SALDO_LABA`. Isi akunnya tidak berganti.
- **O.2, kalimat lama yang dicabut:** bahwa TB tidak seimbang menurut fungsi karena biaya yang sama tercatat dua kali.
- **O.2, hubungan kontrol:** jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`. `IDLE` satu-satunya akun reklasifikasi tanpa lawan.

Bagian P tidak berubah.
