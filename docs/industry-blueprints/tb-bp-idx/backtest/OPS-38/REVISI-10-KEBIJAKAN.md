# Revisi 10: perubahan kebijakan OPS-38

Boleh dibaca penyusun kunci. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah

**Kapal kelolaan yang dilepas tidak disusutkan lagi**
- **K-28a.** Cicilan penyusutan kini turun sejak bulan lepas itu sendiri. Dasar saldo pembuka dan sisanya dikalikan (1 − porsi unit dilepas); cicilan pembelian dikurangi harga perolehan yang ikut dilepas ÷ umur manfaat, dan hasilnya paling sedikit nol. Kalimat lama bahwa pelepasan tidak mengurangi cicilan dihapus. Contoh Maret diperbarui.
- **K-28b.** Ditambah dua pengertian: porsi unit dilepas (unit kelolaan dilepas ÷ unit kelolaan akhir bulan lalu, rata-rata per kelas kapal dan bukan per kapal tertentu) dan harga perolehan pembelian yang ikut dilepas. Nilai buku unit dilepas, hasil kas, dan laba (rugi) pelepasan tetap dihitung seperti sebelumnya.

**Uang jalan dibayar tunai lewat kasbon**
- **K-24.** Ditegaskan bahwa uang jalan tidak berakrual, tidak berutang, dan tidak masuk dasar PPN masukan. Bebannya tetap di beban pokok dan saldo kasbon tetap dihitung seperti sebelumnya.
- **K-66.** Overhead tunai engine tidak lagi memuat uang jalan. Biaya pelabuhan dan agen serta penanganan muatan tetap termasuk.
- **K-81.** Dasar pembelian non-bahan mengikuti K-66, jadi PPN masukan dihitung tanpa uang jalan.
- **K-92.** Utang lain-lain dihitung tanpa uang jalan.

**Hanya angka contoh**
- **K-71** (kas akhir) dan **K-82** (saldo PPN): cara hitung tetap; angka "sekitar" diperbarui.

Saldo pembuka akrual dan utang lain-lain masih menurut cara lama dan tidak diubah; pakai apa adanya. Perubahan saldo Januari karena itu memuat penyesuaian sekali di arus kas operasi dan kas Januari.

Yang ikut bergerak: penyusutan, beban pokok, laba, pajak, dan nilai buku kapal kelolaan di Maret saja; akrual, utang lain-lain, PPN, dan kas sejak Januari; serta jumlah-jumlah yang memuatnya. Revolver dan bunga tidak berubah.

## Bagian O dan P
- **O.1.** Daftar pos rinci tetap 40 dan tidak ada yang diganti. Definisi `L2.E6.PENY_UNIT` diberi keterangan tambahan.
- **O.2.** Tidak ada akun TB baru, dihapus, atau berganti isi.
- **O.3.** Langkah antara porsi unit dilepas dan harga perolehan pembelian ditambahkan ke daftar memo engine.
- **P, pembagi.** Porsi unit dilepas memakai pembagi yang sama dengan nilai buku per unit, dan nol pada keadaan yang sama.

## Masukan
Tidak ada berkas masukan yang berubah. `POS-SALDO.csv` memuat satu baris memo baru, `L2.E6.BRUTO_BARU` (harga perolehan pembelian yang masih dimiliki); baris itu tidak diisi dan mulai dari nol.
