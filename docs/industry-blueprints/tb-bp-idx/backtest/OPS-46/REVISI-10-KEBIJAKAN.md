# REVISI 10, KEBIJAKAN OPS-46

Berkas ini boleh dibaca penyusun kunci. Status: USULAN.

**Tidak ada angka yang berubah.** Aturan nilai kontrak di engine proyek (E7) diperbaiki, tetapi di masukan ini aturan lama dan baru memberi angka yang sama. Semua pos laporan, pos rinci, dan akun TB yang sudah ada tetap sama, jadi kunci tidak perlu dihitung ulang. Yang berubah hanya kalimat, ditambah satu akun TB baru bernilai nol. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **Pembuka bagian B.** Dulu tidak ada angka yang dikunci saat kontrak ditandatangani. Sekarang ada satu pengecualian: nilai kontrak awal yang berasal dari anggaran.
- **K-11 Nilai RAB dan nilai kontrak awal.** Nilai kontrak dari anggaran terkunci pada nilai bulan kontrak berlaku (bulan tanda tangan) dan dipakai tanpa dihitung ulang mulai bulan berikutnya. Kontrak bersaldo pembuka terkunci pada nilai bulan pertama horizon. Nilai kontrak langsung tetap mengikuti isian tiap bulan. Di masukan ini nilai gedung (37.467 juta) dan MEP (16.879 juta) tetap, karena isian anggarannya sama di ketiga bulan.
- **K-12 Harga kontrak per satuan item dan VO.** Yang terkunci adalah jumlah nilai kontrak; pembagiannya ke item tetap memakai anggaran bulan itu, dan nilai VO sah tidak ikut terkunci.
- **K-08 Skenario.** Skenario harga tidak mengenai nilai kontrak yang sudah terkunci. Skenario harga kosong di masukan ini.
- **K-17 Blok yang tidak dipakai.** Kapitalisasi biaya pengembangan kini punya akun pengurang beban sendiri. Porsinya kosong, jadi nilainya nol.
- **K-19a.** Kalimat saldo awal buku pesanan diperbarui: saldo itu tidak lagi hanya memo, karena menentukan kapan nilai kontrak dari anggaran terkunci.

## Bagian O dan P
- **O:** ditambah penanda kontrak sudah berlaku dan akun TB baru `KAPITALISASI_BIAYA` (pengurang beban, kredit), nol di ketiga bulan. Kalimat saldo awal buku pesanan ikut diperbarui.
- **Pos rinci:** tetap 40 pos dan tidak ada yang diganti.
- **P:** tidak berubah.

## Cabang yang tidak teruji masukan ini
- kunci nilai kontrak yang benar-benar mengubah angka: butuh anggaran, markup, potongan negosiasi, atau skenario harga yang berbeda antarbulan;
- kontrak dari anggaran yang ditandatangani sesudah Januari, dan kontrak lama tanpa saldo pembuka buku pesanan;
- kapitalisasi biaya pengembangan: porsinya kosong.

## Masukan
Tidak ada berkas masukan yang berubah. `POS-SALDO.csv` memuat dua baris memo baru, `L2.E7.KONTRAK_BERLAKU` dan `L2.E7.NILAI_KONTRAK_AWAL`. Keduanya tidak diisi di `masukan/saldo_awal.csv` dan dianggap nol.
