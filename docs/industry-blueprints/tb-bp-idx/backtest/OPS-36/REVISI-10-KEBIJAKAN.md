# Revisi 10: perubahan kebijakan OPS-36

Boleh dibaca penyusun kunci. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah

**Backend special bid hanya atas unit kanal `proyek special bid` (angka berubah)**
- **K-28b.** Insentif prinsipal per produk kini terdiri dari dua bagian: MDF per unit atas unit terjual di semua kanal, dan backend special bid per unit atas unit terjual di kanal `proyek special bid` saja. Keduanya tetap memakai unit sebelum retur. Dulu backend juga dihitung atas unit reseller dan system integrator. Insentif per unit kini angka rata-rata yang berubah tiap bulan, bukan lagi jumlah MDF dan backend. Klaim barang rusak tidak berubah.
- **K-84 (hanya kalimat keadaan masukan).** Cara hitung tetap. Saldo utang PPh di masukan ini kini negatif (lebih bayar) di ketiga bulan; sebelumnya positif. Saldo negatif tetap berada di liabilitas modal kerja dan tidak dipindah ke aset.
- **K-71 (hanya kalimat keadaan masukan).** Cara hitung tetap. Perkiraan kas akhir Januari dan Maret serta jumlah penarikan dan pelunasan revolver bergeser.

**Jam awak dibagi unit berbobot aktivitas `muat dan kirim`, bukan unit terkirim (angka tetap)**
- **K-15b.** Jam awak per unit kini dihitung per unit **ditangani** aktivitas `muat dan kirim` (K-21, sudah dikalikan bobot arus), bukan per unit terkirim semua kanal. Pembilangnya tetap. Di masukan ini bobotnya 1 untuk arus keluar dan kosong untuk arus lain, jadi angkanya sama dengan sebelumnya.
- **K-22.** Ditegaskan bahwa jam orang aktivitas `muat dan kirim` tepat sama dengan jumlah atas kanal dari (trip × jam awak per trip). Cara hitung utilisasi tetap.

Paragraf pembuka juga berubah pada urutan hitung: jam awak per unit dihitung sesudah unit ditangani (K-21), jadi di bagian C.

K-10, K-15a, K-21, K-28c, K-37, K-52, K-90, K-93, dan K-96 sudah diperiksa dan kalimatnya tidak berubah; K-28c, K-37, dan K-96 angkanya ikut bergerak.

Yang ikut bergerak sejak Januari: insentif prinsipal, klaim terhitung, klaim ditolak, dan piutang prinsipal; beban pokok, laba, pajak kini, utang PPh, saldo laba, arus kas operasi, dan kas. Revolver bergerak di Februari dan Maret, bunga revolver di Maret. Jumlah-jumlah yang memuatnya ikut. Penjualan, pengiriman, pembelian, rabat, persediaan, biaya gudang, SDM, piutang usaha, dan PPN tidak berubah.

## Bagian O dan P
- **O.1.** Daftar pos rinci tetap 40 dan tidak ada yang diganti. Definisi `L2.E1.INSENTIF_RP`, `L2.E1.JAM_ORANG`, dan `L3.OPS36.JAM_AWAK_UNIT` disesuaikan. Label `L3.OPS36.JAM_AWAK_UNIT` di `POS-RINCI.csv` menjadi "Jam awak per unit ditangani muat dan kirim".
- **O.2.** Tidak ada akun TB baru, dihapus, atau berganti isi.
- **O.3 (memo).** Definisi insentif per unit disesuaikan dengan K-28b.
- **P(a).** Kanal `proyek special bid` kini juga dirujuk dengan nama persis (K-28b), selain aktivitas `muat dan kirim`.
- **P(b).** Pembagi jam awak yang dijaga kini jumlah unit ditangani `muat dan kirim`. Unit terjual tiap produk ditambahkan sebagai pembagi yang dijaga untuk insentif per unit.

## Masukan
Tidak ada berkas masukan yang berubah. Di `DAFTAR-INPUT.csv` hanya label `L3.OPS36.BACKEND_BID_UNIT` yang berubah, menjadi "Backend special bid per unit terjual di kanal special bid".
