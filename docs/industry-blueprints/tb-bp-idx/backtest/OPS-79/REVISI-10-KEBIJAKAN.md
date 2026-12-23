# Revisi 10: perubahan kebijakan OPS-79

Boleh dibaca penyusun kunci. Kebijakan yang tidak disebut di sini tidak berubah. "Tunjangan awak" di kebijakan paket ini adalah pos yang oleh engine disebut "uang jalan".

## K-nn yang berubah

**Tunjangan awak (uang jalan) dibayar tunai lewat kasbon: angka berubah**
- **K-124.** Ditegaskan bahwa tunjangan awak tidak berakrual, tidak berutang, dan tidak masuk dasar PPN masukan. Bebannya tetap di beban pokok dan saldo kasbon tetap dihitung seperti sebelumnya.
- **K-138.** Overhead tunai E6 tidak lagi memuat tunjangan awak. Jasa prasarana tetap termasuk.
- **K-153.** Baris overhead tunai mengikuti K-138.
- **K-66.** Akrual dihitung tanpa tunjangan awak.
- **K-81.** Dasar pembelian non-bahan mengikuti K-138, jadi PPN masukan dihitung tanpa tunjangan awak.
- **K-92.** Utang lain-lain dihitung tanpa tunjangan awak.

Saldo pembuka akrual dan utang lain-lain dipakai apa adanya dari masukan. Perubahan saldo Januari, dan karena itu arus kas operasi dan kas Januari, bisa memuat penyesuaian sekali.

**Kapal kelolaan yang dilepas tidak disusutkan: hanya kalimat, angka tetap**
- **K-128a.** Ditambah aturan pelepasan: kapal yang dilepas tidak disusutkan di bulan lepas, dan porsi yang dilepas dihitung rata-rata per kelas kapal, bukan per kapal tertentu. Tidak ada pelepasan di masukan ini, jadi cicilan penyusutan dan nilai buku tidak berubah.
- **K-118.** Hitungan tidak berubah. Ditegaskan bahwa isian kapal dilepas di sana hanya mengubah jumlah kapal, bukan penyusutan.

**Hanya angka penanda "di masukan ini" yang diperbarui:** K-71, K-82. Cara hitungnya tetap.

Yang ikut bergerak: akrual, utang lain-lain, PPN, dan kas sejak Januari; revolver di Maret; serta jumlah-jumlah yang memuatnya. Pendapatan, beban pokok, laba, pajak penghasilan, dan ekuitas tidak berubah.

## Bagian O dan P
- **O.1.** Daftar pos rinci tetap 40 dan tidak ada yang diganti. Definisi `L2.E6.PENY_UNIT` diberi keterangan bahwa kapal yang dilepas tidak termasuk sejak bulan lepas.
- **O.2.** Tidak ada akun TB baru, dihapus, atau berganti isi. Baris ARM_UJ diberi keterangan bahwa tunjangan awak tidak ada di akrual, utang lain-lain, dan PPN masukan.
- **O.3.** Langkah antara penyusutan kapal ditambahkan ke daftar memo engine.
- **P(b).** Unit kelolaan bulan lalu ditambahkan ke daftar pembagi yang dijaga; tidak nol di masukan ini.

## Masukan
Tidak ada berkas masukan yang berubah. `POS-SALDO.csv` memuat satu baris memo baru, `L2.E6.BRUTO_BARU` (harga perolehan pembelian yang masih dimiliki); baris itu tidak diisi dan mulai dari nol.
