# Revisi 11 kebijakan PRD-77

Status: USULAN. Jenis paket: `penuh` (masukan, angka laporan, dan akun TB berubah). Berkas ini boleh dibaca penyusun kunci. Kalimat lengkapnya ada di `KEBIJAKAN.md`; nomor yang tidak disebut di sini tidak berubah.

## 1. Masukan yang berubah

| Berkas | Dulu | Sekarang |
|---|---|---|
| `masukan/isian.csv` | `L3.PRD77.SISA_UMUR_KOMPONEN` satu baris untuk semua bulan: 36 | tiga baris: 2027-01 = 36, 2027-02 = 35, 2027-03 = 34 |

`saldo_awal.csv`, `tb_awal.csv`, `anggota.csv`, dan `periode.csv` tidak berubah.
Tiga input baru di `DAFTAR-INPUT.csv` (pembayaran, pemakaian, dan bagian hangus hak ambil-atau-bayar bahan) dan satu saldo baru di `POS-SALDO.csv` (saldo hak itu) tidak diisi, jadi nol.

## 2. K-nn yang mengubah angka
- **K-17b (komponen utama).** Sisa umur termasuk bulan berjalan dan berkurang satu tiap bulan. Bagi saldo akhir bulan lalu dengan angka yang diisi untuk bulan itu; jangan dikurangi satu lagi. Januari tidak berubah; deplesi Februari dan Maret naik.

Yang ikut berubah di Februari dan Maret karena K-17b: saldo komponen utama, beban pokok, laba kotor, laba usaha, laba sebelum pajak, penyusutan total, PPh dan utang PPh, laba bersih, laba komprehensif, saldo laba, liabilitas modal kerja, jumlah aset, jumlah liabilitas, dan ekuitas. EBITDA, kas, arus kas, PPN, piutang, persediaan, dan hak perjanjian tidak berubah.

## 3. K-nn yang rumus atau kalimatnya berubah tanpa mengubah angka
- **K-141 (utang kontraktor).** Utang akhir kini paling besar saldo awal ditambah tagihan bulan itu termasuk PPN. Batas ini tidak mengikat di ketiga bulan, jadi saldonya sama seperti dulu.
- **K-34.** Menamai "biaya konversi" E3 = upah langsung + energi proses + overhead per produk. Biaya produksi tetap sama. Angka biaya konversi dipakai akun TB baru.
- **K-134 dan K-144.** Menambah keterangan akun TB: perlengkapan E5 lewat `HPP`; bunga dikapitalisasi lewat `KAPITALISASI_BUNGA`, sedangkan `BUNGA_BANK` tetap bruto.
- **K-17, K-37, K-81, K-95, dan tabel ekspor di K-155.** Menyebut hak ambil-atau-bayar bahan, yang kosong di masukan ini. Bila diisi, haknya aset operasi, pembayarannya masuk dasar PPN masukan, dan pemakaian serta bagian hangusnya beban pokok. Ini berbeda dari kekurangan ambil-atau-bayar bahan bakar di K-17a, yang tidak berubah.

## 4. Bagian O
- **O.1:** definisi `L3.PRD77.DEPLESI_KOMPONEN` (sisa umur per bulan) dan `L2.E5.UTANG_KONTRAKTOR` (batas K-141). Daftar `POS-RINCI.csv` tidak berubah (39 pos).
- **O.2, akun baru yang bernilai.** Keduanya pengurang beban, saldo kredit (ditulis negatif), kumulatif sejak Januari:
  - `BIAYA_DISERAP` = minus (upah langsung E3, K-33 + energi proses E3, K-28 + overhead per produk E3, K-32). Tidak termasuk bahan, beban kapasitas menganggur, deplesi, provisi, ambil-atau-bayar, dan semua biaya E5. Tidak dikurangi kredit abu.
  - `KAPITALISASI_BUNGA` = minus bunga dikapitalisasi ke hak (K-144).
- **O.2, akun yang berganti isi:** `HPP` = beban pokok listrik (K-35) + pemakaian perlengkapan baca meter E5 kedua tipe (K-127). Upah, energi, dan overhead E5 tidak masuk akun ini.
- **O.2, akun baru bernilai nol:** `K3_HAK_BAHAN` (aset) dan `K3_BEBAN_HAK_BAHAN` (beban).
- **O.2, akun lama yang angkanya berubah karena K-17b (Februari dan Maret):** `K3_DEPLESI`, `K3_ASET_ENGINE`, `PAJAK_KINI`, `UTANG_PPH`, `SALDO_LABA`. Isi akunnya tidak berganti.
- **O.2, kalimat lama yang dicabut:** bahwa TB tidak seimbang menurut fungsi karena biaya yang sama tercatat dua kali.
- **O.2, hubungan kontrol:** jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif (tanpa penghasilan komprehensif lain) + saldo `IDLE`. `IDLE` satu-satunya akun reklasifikasi tanpa lawan.

Bagian P tidak berubah.
