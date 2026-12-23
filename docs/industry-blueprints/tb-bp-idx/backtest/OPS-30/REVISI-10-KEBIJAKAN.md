# Revisi 10: perubahan kebijakan OPS-30

Boleh dibaca penyusun kunci. Kebijakan yang tidak disebut di sini tidak berubah.

**Tidak ada angka yang berubah di paket ini.** Hanya kalimat yang berubah; kunci tidak perlu dihitung ulang. Sebabnya: di masukan ini bobot arus keluar aktivitas `muat dan kirim` adalah 1, sedangkan bobot arus masuk dan arus returnya kosong. Maka jumlah unit ditangani aktivitas itu sama dengan jumlah unit terkirim, dan pembagi lama dan baru memberi hasil yang sama.

## K-nn yang berubah

**Jam awak dibagi unit berbobot aktivitas `muat dan kirim`, bukan unit terkirim**
- **K-15b.** Jam awak per unit kini dihitung per unit **ditangani** aktivitas `muat dan kirim` (K-21, sudah dikalikan bobot arus), bukan per unit terkirim semua kanal. Pembilangnya tetap: jumlah atas kanal dari trip armada sendiri × jam awak per trip. Unit gerai segar yang dikirim pihak ketiga tetap ikut di pembagi.
- **K-22.** Ditegaskan bahwa jam orang aktivitas `muat dan kirim` tepat sama dengan jumlah atas kanal dari (trip armada sendiri × jam awak per trip). Cara hitung utilisasi tetap.
- **K-52.** Cara hitung upah harian tetap. Kalimat jam orang `muat dan kirim` disesuaikan: seluruh jam awak semua trip armada sendiri dibayar.

Paragraf pembuka juga berubah pada urutan hitung: jam awak per unit dihitung sesudah unit ditangani (K-21), jadi di bagian C, bukan di bagian B.

K-15a, K-21, K-32, dan K-33 sudah diperiksa dan tidak berubah.

## Bagian O dan P
- **O.1.** Daftar pos rinci tetap 40 dan tidak ada yang diganti. Definisi `L3.OPS30.JAM_AWAK_UNIT` dan `L2.E1.JAM_ORANG` disesuaikan. Label `L3.OPS30.JAM_AWAK_UNIT` di `POS-RINCI.csv` menjadi "Jam awak per unit ditangani muat dan kirim".
- **O.2.** Tidak ada akun TB baru, dihapus, atau berganti isi.
- **P (pembagi yang dijaga).** Pembagi jam awak yang dijaga kini jumlah unit ditangani `muat dan kirim`, bukan jumlah unit terkirim.

## Masukan
Tidak ada berkas masukan yang berubah.
