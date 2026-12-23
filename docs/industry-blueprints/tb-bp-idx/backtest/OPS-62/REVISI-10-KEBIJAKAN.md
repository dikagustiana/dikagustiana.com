# Revisi 10: perubahan kebijakan OPS-62

Boleh dibaca penyusun kunci. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah

**Truk kelolaan yang dilepas tidak disusutkan lagi**
- **K-124.** Truk yang dilepas tidak disusutkan di bulan lepas dan sesudahnya. Ada pengertian baru, porsi unit dilepas (unit kelolaan dilepas ÷ unit kelolaan akhir bulan lalu), dihitung rata-rata per kelas truk dan bukan per truk tertentu. Dasar penyusutan saldo pembuka dan sisanya dikalikan (1 − porsi itu); cicilan pembelian baru dikurangi harga perolehan yang ikut dilepas ÷ umur manfaat dan paling sedikit nol. Kalimat lama bahwa pelepasan tidak mengurangi cicilan dihapus.
- **K-125.** Nilai buku truk dilepas, hasil kas, dan rugi pelepasan dihitung seperti sebelumnya. Hanya ditegaskan bahwa nilai bukunya memakai akhir bulan lalu.
- **K-111.** Hitungan tidak berubah. Ditegaskan bahwa truk yang dilepas Maret masih dihitung sebagai truk tersedia di Maret walaupun penyusutannya sudah berhenti.

**Uang jalan dibayar tunai lewat kasbon**
- **K-120.** Ditegaskan bahwa uang jalan tidak berakrual, tidak berutang, dan tidak masuk dasar PPN masukan. Bebannya tetap di beban pokok dan saldo kasbon tetap dihitung seperti sebelumnya.
- **K-138.** Overhead tunai E6 tidak lagi memuat uang jalan. Tol dan retribusi serta angkutan pihak ketiga tetap termasuk.
- **K-155.** Baris overhead tunai mengikuti K-138.
- **K-66.** Akrual dihitung tanpa uang jalan.
- **K-81.** Dasar pembelian non-bahan mengikuti K-138, jadi PPN masukan dihitung tanpa uang jalan.
- **K-92.** Utang lain-lain dihitung tanpa uang jalan.

Saldo pembuka akrual dan utang lain-lain dipakai apa adanya dari masukan. Perubahan saldo Januari, dan karena itu arus kas operasi dan kas Januari, bisa memuat penyesuaian sekali.

**Hanya angka penanda "di masukan ini" yang diperbarui:** K-71, K-82, K-84, K-101, K-137. Cara hitungnya tetap.

Yang ikut bergerak: akrual, utang lain-lain, PPN, dan kas sejak Januari; revolver di Maret; penyusutan, beban pokok, laba, pajak, dan nilai buku truk umum di Maret; serta jumlah-jumlah yang memuatnya.

## Bagian O dan P
- **O.1.** Satu pos rinci **ditambah**: `L3.OPS62.HARI_PIUTANG` (hari piutang gabungan). Jumlah pos menjadi 40; tidak ada yang dihapus. Pembaginya kini jumlah pendapatan jasa dan material yang kotor. Definisi `L2.E6.PENY_UNIT` diberi keterangan bahwa truk yang dilepas tidak termasuk sejak bulan lepas.
- **O.2.** Tidak ada akun TB baru, dihapus, atau berganti isi. Baris ARM_UJ diberi keterangan bahwa uang jalan tidak ada di akrual, utang lain-lain, dan PPN masukan.
- **O.3.** Kalimat "hari piutang bukan angka hari yang benar" dihapus. Langkah antara penyusutan truk ditambahkan ke daftar memo engine.
- **P(b).** Pembagi porsi unit dilepas (unit kelolaan bulan lalu) dan pembagi hari piutang ditambahkan ke daftar pembagi yang dijaga; keduanya tidak nol di masukan ini.

## Masukan
Tidak ada berkas masukan yang berubah. `POS-SALDO.csv` memuat satu baris memo baru, `L2.E6.BRUTO_BARU` (harga perolehan pembelian yang masih dimiliki); baris itu tidak diisi dan mulai dari nol.
