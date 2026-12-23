# Revisi 10: perubahan kebijakan OPS-28

Boleh dibaca penyusun kunci. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah

**Jam awak dibagi unit berbobot aktivitas `muat dan kirim`, bukan unit terkirim**
- **K-15b.** Jam awak per unit kini dihitung per unit **ditangani** aktivitas `muat dan kirim` (K-21, sudah dikalikan bobot arus), bukan per unit terkirim semua kanal. Pembilangnya tetap: jumlah atas kanal dari trip armada sendiri × jam awak per trip.
- **K-22.** Ditegaskan bahwa jam orang aktivitas `muat dan kirim` kini tepat sama dengan jumlah atas kanal dari (trip × jam awak per trip); sebelumnya sebagian jam awak hilang karena bobot arus keluar di bawah 1. Kalimat keadaan masukan di K-22 juga berubah: utilisasi penentu kini aktivitas `muat dan kirim` di ketiga bulan (sebelumnya `ambil dan kemas`). Cara hitung utilisasi tetap.
- **K-52.** Cara hitung upah harian tetap. Kalimat jam orang `muat dan kirim` disesuaikan: seluruh jam awak semua trip armada sendiri dibayar.
- **K-31 (hanya kalimat keadaan masukan).** Cara hitung tetap. Karena utilisasi penentu naik, faktor serap kini dibatasi 1 di Januari dan Februari; Maret tetap di bawah 1.

Paragraf pembuka juga berubah pada urutan hitung: jam awak per unit dihitung sesudah unit ditangani (K-21), jadi di bagian C, bukan di bagian B.

K-15a, K-21, K-32, dan K-33 sudah diperiksa dan tidak berubah kalimatnya; angkanya ikut berubah bila memakai jam orang.

Yang ikut bergerak: jam orang dan utilisasi `muat dan kirim`, faktor serap, beban kapasitas menganggur, biaya gudang per produk, upah harian dan upah layan per produk, beban pokok, laba, pajak, utang gaji, utang PPh, arus kas operasi, dan revolver sejak Januari; bunga revolver sejak Februari; serta jumlah-jumlah yang memuatnya. Penjualan, pengiriman, pembelian, persediaan, dan PPN tidak berubah.

## Bagian O dan P
- **O.1.** Daftar pos rinci tetap 40 dan tidak ada yang diganti. Definisi `L3.OPS28.JAM_AWAK_UNIT` dan `L2.E1.JAM_ORANG` disesuaikan. Label `L3.OPS28.JAM_AWAK_UNIT` di `POS-RINCI.csv` menjadi "Jam awak per unit ditangani muat dan kirim".
- **O.2.** Tidak ada akun TB baru, dihapus, atau berganti isi.
- **P(b).** Pembagi jam awak yang dijaga kini jumlah unit ditangani `muat dan kirim`, bukan jumlah unit terkirim.

## Masukan
Tidak ada berkas masukan yang berubah.
