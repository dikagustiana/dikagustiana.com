# CATATAN PENYUSUN KUNCI OPS-44

Kunci dihitung dari `KEBIJAKAN.md` dan `masukan/` apa adanya (masukan tidak diubah). Skrip: `/home/claude/skenario_ops44/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`). Lapis umum mengikuti pola `skenario_ops41/hitung.py`, dibaca ulang butir demi butir; bagian B sampai E ditulis baru.

## A. Tafsiran yang dipakai

1. **Presisi dan pembulatan (K-01).** Semua hitungan pecahan penuh. Saldo pembuka dipakai seperti tertulis (sudah bulat rupiah). `kunci.csv` dibulatkan ke rupiah per baris, jadi jumlah baris yang dibulatkan bisa berselisih 1 rupiah dari baris totalnya.
2. **K-112 harga VO.** Pembagi = jumlah anggaran biaya langsung kontrak **tanpa** VO dan tanpa overhead (224,4 M), sesuai contoh angkanya. Pembagi progres dan amortisasi mobilisasi (K-113, K-126) memakai anggaran **termasuk** VO kumulatif (225,03 M sejak Februari).
3. **K-126 mobilisasi kontrak utama.** Januari dibagi 224,4 M, Februari dan Maret 225,03 M; amortisasi bulan lalu tidak dihitung ulang.
4. **K-114.** Sisa biaya langsung = (anggaran termasuk VO − nilai terpasang kumulatif) × 1,02 untuk kontrak utama; kenaikan 2% tidak dikenakan pada sisa overhead.
5. **K-119 pelunasan uang muka.** Porsi uang muka kontrak utama (5%) tetap memotong termin walaupun tanda tangannya sebelum horizon. Uang muka hauling = nilai kontrak **awal** Januari × 10%; terminnya dari nilai **efektif** (hauling tanpa VO, jadi tidak berpengaruh).
6. **K-119 retensi Maret kontrak sewa alat.** Ditagih = saldo lalu + ditahan Maret, masuk dasar piutang bulan itu dan dikalikan faktor PPN di piutang (K-90), tetapi tidak masuk dasar PPN keluaran (K-80). Dampaknya: piutang Maret memuat PPN 11% atas retensi yang tidak pernah terutang. Diikuti sesuai K-90.
7. **K-22 target stok.** Pembilang pemakaian bulan berikut (Maret memakai Maret sendiri), pembagi hari kalender bulan **itu**.
8. **K-28.** Penyusutan 4 unit baru penuh di Februari dan Maret; unit baru menambah kebutuhan operator, unit-hari siap, dan premi asuransi mulai Maret (unit tersedia = unit akhir bulan lalu).
9. **K-11 alat bantu Maret.** Unit keluar Maret tidak mengurangi unit tersedia Maret.
10. **K-38, K-66.** Overhead tunai armada memuat perbaikan kerusakan **bruto**. Mobilisasi dan demobilisasi tidak masuk akrual, utang, maupun PPN.
11. **K-62.** Kendaraan sarana lapangan tidak disusutkan pada bulan pelepasan (Maret); peralatan bengkel baru disusutkan penuh mulai Februari. Akumulasi pembuka dipakai apa adanya walaupun untuk beberapa aset tidak sama dengan umur berjalan × penyusutan bulanan.
12. **K-64.** Bunga sewa Februari nol; bunga Maret dari liabilitas sesudah pembayaran Februari.
13. **K-65.** Saldo pembuka 9 juta dibagi 3 bulan; pembayaran Januari 36 juta dibagi 12 bulan, keduanya mulai Januari.
14. **K-82, K-84.** Saldo PPN Februari dan Maret negatif tetap di liabilitas modal kerja; setoran Maret nol. Utang PPh positif di ketiga bulan.
15. **Akun TB (O.2).** Semua 138 akun ditulis. `SALDO_LABA` memuat laba berjalan dan dividen. Akun yang tidak punya arus atau saldo ditulis nol menurut kalimat "Akun lain di `AKUN-TB.csv` bernilai nol"; ini termasuk `HPP`, `ELIMINASI`, dan `MAP`, yang tidak disebut satu per satu di O.2. `IDLE` mencatat ulang biaya yang sudah ada di akun sifat, jadi dikeluarkan dari uji neraca saldo.
16. **`kunci_rinci.csv`.** Kombinasi tanpa isian (misalnya jam operasi excavator hauling, tarif efektif item yang tidak ada di kontrak) ditulis 0.000000. Utilisasi, progres, dan persentase penyelesaian ditulis sebagai pecahan.

## B. Pos yang dilewati

Tidak ada. 41 pos laporan × 3 bulan, 138 akun × 3 bulan, dan 40 pos rincian terisi semua.

## C. Tentang independensi

- Tidak ada registry, mesin, hasil, `paket/`, `CATATAN-PAKET.md`, atau `tulis_masukan.py` yang dibuka. Nama `tulis_masukan.py` terlihat saat memeriksa apakah folder skrip sudah ada; isinya tidak dibaca.
- `KEBIJAKAN.md` sendiri memuat sejumlah angka hasil (misalnya faktor serap, beban menganggur, nilai VO, biaya armada kontrak utama Januari, premi operator, retensi ditagih). Angka itu tidak dipakai sebagai masukan, tetapi sesudah hitungan jadi dibandingkan dan cocok. Untuk pos tersebut kunci **bukan** bukti yang sepenuhnya buta.

## D. Yang tidak teruji oleh masukan ini

- Kerugian kontrak (K-119c), batas pembelian nol (K-22), revolver (K-71), rugi fiskal awal, dan PPh negatif tidak pernah aktif.
- Pelunasan uang muka selalu ditentukan termin × porsi; batas saldo uang muka tidak pernah mengikat.
- Persen penyelesaian 1 hanya terjadi karena sisa biaya nol, bukan karena dibatasi.
- Input skenario, valas, bulan aktual, varians, komisi, listing, dan blok K-14/K-17 kosong.
- `KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv`, jadi ia memperlihatkan langkah, bukan hitungan kedua. Pemeriksaan terpisahnya: kas metode langsung, neraca saldo dari baris akun, dan identitas K-141.
