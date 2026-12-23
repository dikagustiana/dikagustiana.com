# CATATAN PENYUSUN KUNCI: OPS-78 (REKAAN)

Bahan yang dipakai: `KONTRAK.md`, `KEBIJAKAN.md` OPS-78, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `masukan/*.csv` (hanya dibaca). Pola lapis umum dari `skenario_prd01/hitung.py`, `tulis.py`, dan berkas kunci PRD-01. Skrip kunci: `/home/claude/skenario_ops78/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Masukan dibaca langsung dari CSV, tidak ada angka yang diketik ulang, dan tidak ada yang diubah.

## A. Pengakuan soal independensi

1. Berkas `tugas/TAMBAHAN-KUNCI-G.md` saya baca utuh dengan satu perintah, jadi bagian "Untuk PENULIS KEBIJAKAN" dan "Pelajaran gelombang 1" ikut terbaca, padahal tugas meminta bagian penyusun kunci saja. Isinya aturan kerja, bukan rumus atau angka.
2. Perintah `ls /home/claude/skenario_ops78/` memperlihatkan nama berkas `tulis_masukan.py`. Berkas itu tidak dibuka.
3. Tidak ada yang dibuka, dicari, atau dijalankan dari `registry-*.csv`, `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `kartu/`, `specs56/`, folder `keluaran*`, `CATATAN-PAKET.md`, `hasil.csv`, `banding*.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `uji_*.py`, `bandingkan.py`, `banding_rinci.py`, `/tmp`, atau `.xlsx`. Tidak ada mesin hitung yang dijalankan selain skrip saya sendiri.

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **Akun TB PPh dan PPh 29.** Berkas `AKUN-TB` tidak punya akun PPh 29. Yang saya pakai: `UTANG_PPH` = −(saldo awal + beban pajak kini kumulatif − PPh 29 kumulatif) dan `PPH25` = angsuran kumulatif, sehingga jumlah keduanya sama dengan saldo bertanda K-84. Terpengaruh: `AKUN:UTANG_PPH` Maret.
2. **Akun TB yang dilewati.** `SALDO_LABA` tidak ditulis: aturan KONTRAK butir 9 (saldo = baris SALDO, termasuk laba berjalan) bertentangan dengan penyajian akun laba rugi kumulatif. `AKUM_OCI` ditulis +30.000.000 (debit) mulai Maret. `ROU` ditulis neto sesudah penyusutan.
3. **Pemetaan akun laba rugi (O.2).** `HPP` = beban pokok per produk E3 saja. `IDLE` = E3 + E10. `OVH_*` dan `K14_OVH_*` = bagian dasar + bagian mengikuti kegiatan. `GAJI_POKOK` = gaji termasuk lembur, semua kelompok. `JASA_MANAJEMEN` = alokasi biaya bersama entitas. `LAIN_LAIN` = input lain-lain (kredit). `PENY` = register saja. Akun yang tidak hidup ditulis nol.
4. **K-215a: imbalan layanan berulang selama komitmen.** Diambil langsung dari `L2.E10.KOMITMEN_KONTRAK` (Rp per pelanggan, menurut label). Nilainya tidak dikalikan bulan dan tidak diubah. Terpengaruh: `PDPT_PERANGKAT`, `ASET_BUNDEL`, `TAGIH`, garansi, iuran.
5. **Amortisasi dan penyusutan dari saldo akhir bulan lalu ÷ umur.** Ini berlaku untuk realisasi bundel, pendapatan biaya sambung, amortisasi komisi, penyusutan perangkat dipasang, dan amortisasi perangkat lunak. Kalimat kebijakan saya ikuti apa adanya, jadi angkanya menurun tiap bulan, bukan garis lurus dari saldo awal. Umur (`UMUR_PELANGGAN`, `UMUR_PERANGKAT`, `UMUR_MANFAAT`) dipakai tetap setiap bulan.
6. **K-66: dasar akrual beban umum.** Hanya 14 pos beban umum tunai yang masuk; alokasi biaya bersama entitas tidak masuk (dibayar tunai, K-45). Terpengaruh: `AKRUAL`, `MK_LIAB`.
7. **K-81: beban penjualan engine.** Komisi perpanjangan (nol) masuk dasar non-bahan; amortisasi komisi tidak. Promosi masuk dasar; komisi lapis umum (kosong) tidak.
8. **K-103: pengukuran kembali imbalan kerja.** Kenaikan liabilitas imbalan sebesar 30 juta di Maret ikut dalam kenaikan liabilitas MK. Karena itu operasi dikurangi lagi 30 juta sebagai penyesuaian nonkas. OCI = −30 juta.
9. **K-17b dan K-224: kas retribusi dan iuran.** Kas keluar dihitung sebesar beban − kenaikan utang, lewat perubahan liabilitas MK. Realisasi provisi pembongkaran dan klaim garansi diperlakukan sama.
10. **K-220: kas prabayar.** Kas ini tidak dikenai PPN, karena porsi kena PPN kanal ritel air nol. Kas diterima dibatasi nol sesuai butir 4; batas itu tidak pernah mengikat.
11. **K-213: batas atas blok kosong.** Berarti tanpa batas. Blok progresif dihitung sebagai pemakaian − batas bawah.
12. **K-21 dan K-22: jasa transmisi kapasitas dipesan.** Unit masuk tahap nol di semua tahap, dan input produksinya = volume produksi. Ia menerima pool 7 (luas 500) dan pool 9 (volume produksi 10.000.000 m3) saja. Biaya per unitnya dibagi volume 10.000.000.
13. **K-29: penyusutan PABRIK untuk pool 3 E3 dan pool 4 E10.** Termasuk penyusutan aset hak guna tangki terminal (tujuan PABRIK) mulai Februari, dan penyusutan perluasan jaringan pipa mulai Maret.
14. **K-31 dan K-234: cakupan beban menganggur.** Faktor serap dikenakan ke bagian tetap semua pool, termasuk pool SDM dan penyusutan. Pool 1 E10 seluruhnya tetap (K-233).
15. **Kalimat "unit terjual" untuk pengiriman (K-40).** Ongkos kirim kosong, jadi tafsirannya tidak berpengaruh.
16. **Indeks dimensi di `kunci_rinci.csv`.** Pos berdimensi `p,c` dan `o,c` ditulis untuk semua kombinasi anggota lingkup engine (6 × 5 dan 4 × 5). Kombinasi yang tidak diisi bernilai nol.
17. **Laba pelepasan kendaraan.** Harga dan akumulasi diambil per akhir Februari (akumulasi 2.268.750.000). Laba = 1.500.000.000 − 1.331.250.000 = 168.750.000. Penyusutan Maret nol.
18. **Saldo pembuka.** Saldo pembuka dipakai apa adanya walau tidak selalu cocok dengan rumus hari (mis. utang gaji pembuka tanpa lembur) atau dengan register (akumulasi pembuka aset). Perubahan Januari dihitung dari angka itu (K-02).

## C. Syarat P

Menurut TAMBAHAN, butir "syarat skenario" tidak berlaku untuk penyusun kunci, dan masukan tidak dibuat ulang. Semua pembagi yang tidak dijaga pada bagian P(b) bernilai tidak nol pada masukan ini; hitungan tidak menemui pembagian dengan nol.

## D. Pemeriksaan sendiri

- `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv` untuk semua akun. Neraca pembuka seimbang (aset 840.667.000.000).
- Setiap bulan: aset = liabilitas + ekuitas; kas akhir = kas awal + arus kas bersih = kas metode langsung (dihitung terpisah); pool E3 dan E10 habis teralokasi ditambah beban menganggur; bagian mengikuti kegiatan dan upah langsung habis teralokasi; penjualan internal = beban pokok gas + air = biaya pasokan E10; mutasi bahan, perangkat, aset kelolaan, provisi, prabayar, dan bundel menutup. Ada 151 butir, semuanya tepat nol dalam pecahan.
- Semua id `isian.csv` ada di DAFTAR-INPUT; semua id `saldo_awal.csv` ada di POS-SALDO; pos `kunci.csv` ada di POS-LAPORAN atau `AKUN:` dari AKUN-TB; id `kunci_rinci.csv` sama dengan POS-RINCI (39 id), dan urutan dimensi indeksnya sesuai.

## E. Belum selesai atau tidak teruji oleh masukan ini

1. Shift tambahan tidak pernah terbuka, jadi pembulatan ke atas dan batas shift cadangan tidak teruji.
2. Rekening koran tidak pernah ditarik (kas selalu di atas minimum).
3. Hal-hal berikut nol atau kosong: produk ikutan, cukai, kemasan, kontrak progres, lisensi, fase teknologi, rilis perangkat lunak, provisi kontrak merugi, komisi perpanjangan, valas, skenario L1.17, uang muka, derivatif, rugi fiskal awal, pengiriman, komisi lapis umum, dan listing.
4. Persediaan meter tidak bergerak, sehingga harga rata-rata meter tidak teruji pada pembelian.
5. Pos memo bagian O.3 (ARR, susut jaringan, ambil-atau-bayar, rasio per m3) tidak masuk kunci.
6. `KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv`. Ia bukan hitungan kedua yang terpisah.

## Revisi 11 (jenis `tb`)

- **Bahan:** `REVISI-11-KEBIJAKAN.md`, bagian O.2, dan K-28, K-31 sampai K-34 di `KEBIJAKAN.md`. K-nn yang kalimatnya berubah (K-17, K-34, K-37, K-95) tidak mengubah hitungan. Skrip lama dijalankan dulu tanpa perubahan dan menghasilkan kunci lama byte demi byte. Salinan kunci dan skrip lama: `/home/claude/skenario_ops78/kunci/lama10/`.
- **Akun yang ditambah:** `BIAYA_DISERAP` = −(upah langsung + energi proses + overhead per produk), dari komponen yang sudah ada di `hitung.py`. Tidak memuat biaya bahan dan biaya E10, beban kapasitas menganggur, atau kredit produk ikutan. Saldo kumulatif: Januari -8.340.053.568; Februari -16.370.949.307; Maret -25.101.050.246. Jumlah bulanannya sama persis dengan pemeriksaan silang di `REVISI-11-KEBIJAKAN.md`.
- **Akun nol:** `K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN` nol menurut O.2 dan tidak ditulis.
- **Kontrol TB (pecahan penuh, `kontrol_tb` di `tulis.py`):** jumlah akun neraca tepat nol di ketiga bulan; jumlah akun laba rugi tepat = −laba bersih kumulatif + saldo `IDLE` di ketiga bulan (laba bersih bulanan 7.317.713.171; 4.432.057.495; 7.870.176.265; saldo `IDLE` 0; 312.137.195; 720.872.710). `SALDO_LABA` tetap tidak ditulis di kunci (butir B.2); untuk kontrol diisi dari saldo neraca akhir bulan (termasuk laba berjalan, sesudah dividen). Kontrol 1 menutup dengan isi itu.
- **Bukti tidak ada yang ikut berubah:** semua 537 baris `kunci.csv` lama sama, ditambah 3 baris baru; `kunci_rinci.csv` sama byte demi byte; masukan tidak disentuh.
- **Tafsiran berisiko baru:** tidak ada; definisi akun cukup jelas dan kedua kontrol menutup tepat. Upah langsung di akun ini hanya porsi biaya bersama E3. Revisi 10 menambah akun `KAPITALISASI_BIAYA` yang nol di masukan ini; kunci tidak ditulis ulang waktu itu, dan sekarang pun baris nol itu tidak ditambahkan. `IDLE` di kontrol = E3 + E10.
