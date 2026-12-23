# Revisi 10: perubahan kebijakan OPS-42

Boleh dibaca penyusun kunci. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah

**Uang jalan dibayar tunai lewat kasbon (mengubah angka)**
- **K-124.** Ditegaskan bahwa uang jalan tidak berakrual, tidak berutang, dan tidak berPPN masukan. Bebannya tetap di beban pokok per kelas dan saldo kasbon tetap dihitung seperti sebelumnya.
- **K-152.** Overhead tunai gabungan tidak lagi memuat uang jalan; pool tunai kedua engine, servis, dan perbaikan darurat tetap termasuk.
- **K-66.** Akrual mengikuti K-152, jadi tanpa uang jalan. Saldo pembuka akrual dan utang lain-lain dipakai apa adanya dari masukan, jadi kas Januari sebelum revolver bisa memuat penyesuaian sekali.
- **K-81.** Dasar pembelian non-bahan mengikuti K-152, jadi PPN masukan dihitung tanpa uang jalan.
- **K-92.** Utang lain-lain dihitung tanpa uang jalan.
- **K-71, K-83, K-84.** Aturannya tetap; hanya angka penanda revolver, pajak kini Februari, dan utang PPh yang diganti.

**Skenario volume hanya sekali (angka tidak berubah, karena skenario kosong)**
- **K-150.** Trip dasar dihitung dari volume jual depot sebelum skenario volume; sebelumnya dari volume jual sesudah skenario.
- **K-112.** Trip armada = trip dasar × faktor skenario volume, jadi faktor itu masuk satu kali.
- **K-08.** Kalimat "sekali lagi" untuk trip armada dihapus.

**Unit kelolaan yang dilepas (tidak hidup di masukan ini)**
- **K-128.** Cicilan pembelian baru dikurangi bagian unit yang dilepas, dengan hasil paling sedikit nol; batas atas dan nilai buku akhir menyebut nilai buku unit dilepas. Penyusutan truk dan tabung yang dibeli Februari tidak berubah.
- **K-128a.** Ditambah ketentuan: unit yang dilepas tidak disusutkan di bulan lepas dan sesudahnya; porsi yang dilepas dihitung rata-rata per kelas unit. Tidak ada unit kelolaan yang dilepas, jadi tetap nol. Tabung keluar (K-110) bukan pelepasan unit kelolaan.

Yang ikut bergerak: akrual, utang lain-lain, PPN masukan, saldo PPN, liabilitas modal kerja, arus kas operasi dan pendanaan, dan pinjaman revolver sejak Januari; setoran PPN, bunga revolver, laba sebelum pajak, pajak kini, utang PPh, laba bersih, saldo laba, ekuitas, dan jumlah liabilitas sejak Februari. Beban pokok, EBITDA, laba usaha, dan aset tidak berubah.

## Bagian O dan P
- **O.1.** Daftar pos rinci tetap 40 dan tidak ada yang diganti. `L2.IF.OVH_TUNAI` berganti isi (tanpa uang jalan) dan angkanya berubah di ketiga bulan. Definisi `L3.OPS42.TRIP_BBM`, `L3.OPS42.TRIP_GAS`, dan `L2.E6.BEBAN_UJ` disesuaikan; angkanya di masukan ini tidak berubah.
- **O.2.** Tidak ada akun TB baru, dihapus, atau berganti isi. Saldo akun UTANG_BANK, AKRUAL, UTANG_LAIN, dan PPN_MASUK berubah sejak Januari; UTANG_PPN, UTANG_PPH, SALDO_LABA, BUNGA_BANK, dan PAJAK_KINI sejak Februari.
- **O.3.** Memo porsi unit dilepas dan harga perolehan pembelian ditambahkan.
- **P-b.** Unit kelolaan akhir bulan lalu yang nol ditambahkan beserta perlakuannya.

## Masukan
Tidak ada berkas masukan yang berubah. `POS-SALDO.csv` memuat satu baris memo baru, `L2.E6.BRUTO_BARU` (harga perolehan pembelian yang masih dimiliki); baris itu tidak diisi dan mulai dari nol.
