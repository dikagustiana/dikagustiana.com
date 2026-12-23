# Revisi 10: perubahan kebijakan OPS-39

Boleh dibaca penyusun kunci. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah

**Uang jalan dibayar tunai lewat kasbon (mengubah angka)**
- **K-24.** Ditegaskan bahwa uang jalan tidak berakrual, tidak berutang, dan tidak berPPN masukan. Bebannya tetap di beban pokok pickup dan saldo kasbon tetap dihitung seperti sebelumnya. Biaya rute tidak ikut dikecualikan.
- **K-66.** Overhead tunai E6 tidak lagi memuat uang jalan; biaya rute, servis, beban carrier, perbaikan darurat, dan pool tunai tetap termasuk. Angka penanda overhead tunai E6 diganti. Saldo pembuka akrual dan utang lain-lain dipakai apa adanya dari masukan, jadi kas Januari bisa memuat penyesuaian sekali.
- **K-155.** Baris "Overhead tunai" di tabel penjumlahan kedua engine: kolom E6 tanpa uang jalan.
- **K-81.** Dasar pembelian non-bahan mengikuti K-66, jadi PPN masukan dihitung tanpa uang jalan.
- **K-92.** Utang lain-lain dihitung tanpa uang jalan.
- **K-71 dan K-82.** Aturannya tetap; hanya angka penanda kas dan saldo PPN lebih bayar yang diganti.

**Skenario volume hanya sekali (angka tidak berubah, karena skenario kosong)**
- **K-150.** M3 konsolidasi dibentuk dari shipment LCL yang diisi, sebelum skenario volume; sebelumnya dari shipment sesudah skenario.
- **K-110.** Faktor skenario volume masuk satu kali, saat m3 konsolidasi menjadi m3 keluar gudang.
- **K-08, K-111, K-151.** Kalimatnya disesuaikan: m3 gudang dan volume ketiga jasa memuat skenario volume tepat satu kali.

**Unit kelolaan yang dilepas (tidak hidup di masukan ini)**
- **K-28.** Ditambah ketentuan: unit yang dilepas tidak disusutkan di bulan lepas dan sesudahnya; porsi yang dilepas dihitung rata-rata per kelas unit. Semua isiannya kosong, jadi tetap nol.

Yang ikut bergerak: akrual, utang lain-lain, PPN masukan, saldo PPN, liabilitas modal kerja, arus kas operasi, kas, dan jumlah aset serta liabilitas sejak Januari. Laba rugi, persediaan, piutang, kasbon, dan ekuitas tidak berubah; revolver tetap tidak bergerak.

## Bagian O dan P
- **O.1.** Daftar pos rinci tetap 40 dan tidak ada yang diganti. Definisi `L3.OPS39.M3_KONSOL`, `L2.E1.VOL_JUAL_BP`, dan `L2.E6.BEBAN_UJ` disesuaikan; angkanya di masukan ini tidak berubah.
- **O.2.** Tidak ada akun TB baru, dihapus, atau berganti isi. Saldo akun KAS, AKRUAL, UTANG_LAIN, dan PPN_MASUK berubah.
- **O.3.** Memo porsi unit dilepas dan harga perolehan pembelian ditambahkan (nol).
- **P(b).** Unit kelolaan akhir bulan lalu ditambahkan ke pembagi yang dijaga dan bernilai nol.

## Masukan
Tidak ada berkas masukan yang berubah. `POS-SALDO.csv` memuat satu baris memo baru, `L2.E6.BRUTO_BARU` (harga perolehan pembelian yang masih dimiliki); baris itu tidak diisi dan mulai dari nol.
