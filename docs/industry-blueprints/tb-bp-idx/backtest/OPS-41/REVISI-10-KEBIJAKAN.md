# Revisi 10: perubahan kebijakan OPS-41

Boleh dibaca penyusun kunci. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah

**Unit kelolaan yang dilepas tidak disusutkan lagi**
- **K-28a.** Cicilan penyusutan kini turun sejak bulan lepas itu sendiri. Dasar saldo pembuka dan sisanya dikalikan (1 − porsi unit dilepas); cicilan pembelian dikurangi harga perolehan yang ikut dilepas ÷ umur ekonomis, dan hasilnya paling sedikit nol. Kalimat lama bahwa pelepasan tidak mengurangi cicilan dihapus.
- **K-28b.** Ditambah dua pengertian: porsi unit dilepas (unit kelolaan dilepas ÷ unit kelolaan akhir bulan lalu, rata-rata per kelas unit dan bukan per unit tertentu) dan harga perolehan pembelian yang ikut dilepas. Nilai buku unit dilepas, hasil kas, dan laba pelepasan tetap dihitung dengan cara yang sama.

**Uang jalan dan tol dibayar tunai lewat kasbon**
- **K-24.** Ditegaskan bahwa uang jalan dan tol tidak berakrual, tidak berutang, dan tidak masuk dasar PPN masukan. Bebannya tetap di beban pokok dan saldo kasbon tetap dihitung seperti sebelumnya.
- **K-66.** Overhead tunai engine tidak lagi memuat uang jalan dan tol. Biaya rute dan penanganan tetap termasuk.
- **K-81.** Dasar pembelian non-bahan mengikuti K-66, jadi PPN masukan dihitung tanpa uang jalan dan tol.
- **K-92.** Utang lain-lain dihitung tanpa uang jalan dan tol. Nomor ini kini bertanda †.

Saldo pembuka akrual dan utang lain-lain dipakai apa adanya dari masukan dan tidak dihitung ulang. Perubahan saldo Januari karena itu bisa memuat penyesuaian sekali di arus kas operasi dan kas Januari.

Yang ikut bergerak: akrual, utang lain-lain, PPN masukan, saldo PPN, kas, dan revolver sejak Januari bila tidak tertahan plafon atau kas minimum (K-71); penyusutan, beban pokok, laba, pajak, dan nilai buku unit kelolaan sejak bulan pelepasan pertama (Februari); setoran PPN dan bunga revolver menurut saldo bulan lalu; serta jumlah-jumlah yang memuatnya.

## Bagian O dan P
- **O.** Langkah antara porsi unit dilepas dan harga perolehan pembelian ditambahkan ke daftar memo engine. Tidak ada akun TB baru, dihapus, atau berganti isi. `POS-RINCI.csv` tetap 40 pos dan tidak ada yang diganti; `L2.E6.PENY_UNIT`, `L2.E6.ASET_UNIT_SALDO`, dan `L2.E6.HPP` mengikuti K-28a yang baru.
- **P, syarat 15.** Ditambah keterangan bahwa kelas yang melepas unit juga punya pembelian unit sebelum bulan lepas. Masukan yang ada sudah memenuhinya; tidak ada yang perlu diubah.

## Masukan
Tidak ada berkas masukan yang berubah. `POS-SALDO.csv` memuat satu baris memo baru, `L2.E6.BRUTO_BARU` (harga perolehan pembelian yang masih dimiliki); baris itu tidak diisi dan mulai dari nol.
