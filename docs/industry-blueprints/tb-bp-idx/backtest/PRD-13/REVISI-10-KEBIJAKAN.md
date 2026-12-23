# Revisi 10: perubahan kebijakan PRD-13

Boleh dibaca penyusun kunci. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah

- **K-26b (harga beli per kg).** Dulu harga harian dibagi faktor setara kering, padahal hilangnya air sudah dihitung di susut proses (K-26a), jadi kadar air terhitung dua kali. Sekarang harga beli adalah harga per kg basah: harga kontrak dan harga harian menurut porsi kontrak, dengan harga harian dipakai apa adanya. Butir 5 dan 6 lama diganti satu butir, dan contoh komoditas Januari ikut berubah.
- **K-26b (kadar air).** Kadar air saat diterima dan kadar air standar jual tidak lagi memengaruhi rupiah apa pun. Keduanya hanya dipakai untuk faktor setara kering, harga per kg setara kering (keduanya tampilan), dan cek kadar air jual yang baru. Porsi kontrak, kadar air awal dan akhir pengeringan, susut proses, dan kg dibeli tidak berubah.
- **K-82 (saldo PPN).** Cara hitung tidak berubah. Kalimat keterangan bahwa saldo Februari negatif di masukan ini dicabut; hitung saldo bertanda dari angka baru.

Rumus kebijakan lain tetap, tetapi angkanya ikut bergerak karena memakai harga beli: harga perolehan dan nilai pembelian (K-26), klaim saat terima (K-27, K-28c), biaya rata-rata, beban pokok, saldo persediaan, dan penyisihan (K-28, K-28a), PPN masukan dan setoran PPN (K-81, K-82), PPh (K-83, K-84), utang usaha (K-91), lalu laba, kas, dan ekuitas. Kg dibeli, jam, utilisasi, biaya gudang, upah, dan pendapatan tidak bergerak.

## Bagian O dan P
- **O.1.** Pos rinci `L3.PRD13.HARGA_BELI_KERING` diganti `L3.PRD13.HARGA_BELI_BASAH` (jumlah tetap 40). Definisi `L3.PRD13.FAKTOR_KERING` diberi keterangan bahwa ia tidak dipakai di harga beli; angkanya tetap.
- **O.2.** Tidak ada akun TB baru, dihapus, atau berganti isi.
- **O.3.** Harga beli per kg setara kering dan cek kadar air jual ditambahkan ke daftar memo lapis khusus.
- **P(b).** Pembagi (1 − kadar air standar) dan faktor setara kering disebut hanya untuk cek dan tampilan.

## Masukan
Tidak ada berkas masukan yang berubah, termasuk saldo pembuka. Isian kadar air saat diterima dan kadar air standar tetap ada di `isian.csv`.
