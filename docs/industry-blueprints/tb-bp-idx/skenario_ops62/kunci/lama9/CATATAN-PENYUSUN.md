# CATATAN PENYUSUN KUNCI: OPS-62 (REKAAN)

Skrip: `/home/claude/skenario_ops62/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Masukan dibaca apa adanya dan tidak diubah.

## A. Independensi

1. Bahan yang dibaca: arahan dan kartu tugas, bagian "Untuk PENYUSUN KUNCI" di `TAMBAHAN-KUNCI-G.md`, `KONTRAK.md`, `KEBIJAKAN.md`, `masukan/`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, baris judul `DAFTAR-INPUT.csv`, serta contoh OPS-40 (`hitung.py`, sebagian `tulis.py`, awal `KUNCI.md` dan `CATATAN-PENYUSUN.md`, beberapa baris kunci).
2. Tidak ada berkas terlarang yang dibuka. Satu perintah `ls /home/claude/tugas` memperlihatkan nama berkas di sana; isinya tidak dibaca.
3. BP-SKEMA disebut KEBIJAKAN sebagai bacaan pendamping, tetapi ada di folder terlarang, jadi tidak dibaca.
4. **KEBIJAKAN memuat banyak angka hasil** (beban pokok kedua engine, saldo PPN, utang PPh, persediaan, kas sebelum revolver, dan lain-lain). Skrip menghitung dari `masukan/` tanpa memakai angka itu, lalu membandingkannya di akhir: 28 rangkaian × 3 bulan cocok sejak hitungan pertama, tanpa penyesuaian. Asal angka penanda itu tidak diketahui. Bila berasal dari mesin, kecocokan ini menunjukkan bahwa teks kebijakan dan angkanya sejalan, bukan bukti bahwa kebijakannya benar.

## B. Tafsiran yang dipakai

1. **Akun TB (O.2).** Semua akun ditulis kecuali `ELIMINASI` dan `MAP` (jenis memo, tidak disebut di O.2). Akun yang disebut nol ditulis nol. Tanda: debit positif, kredit negatif.
2. **`UTANG_PPN` dan `UTANG_PPH`** disajikan bruto: `PPN_MASUK` dan `PPH25` dijumlah sejak Januari dan tidak pernah dihapus oleh setoran atau pelunasan. Saldo awal keduanya nol.
3. **`SALDO_LABA`** = saldo akhir sesudah laba berjalan dan dividen. Akibatnya akun neraca saja sudah berjumlah nol, dan akun laba rugi berdiri terpisah.
4. **`IDLE`** ditulis kumulatif, jadi Maret tetap 67.753.928 walaupun arus Maret nol.
5. **Penyusutan truk khusus Maret (K-124).** Batas "paling banyak nilai buku" diterapkan setelah pelepasan dan pembelian; tidak mengikat.
6. **Pelepasan truk (K-125).** Nilai buku per unit memakai saldo akhir Februari, sedangkan penyusutan Maret kelas itu tetap penuh 90 juta.
7. **Nilai kini sewa (K-64).** Anuitas di muka: Σ 45.000.000 ÷ 1,01^n untuk n = 0 sampai 23.
8. **Target stok (K-26, K-118).** Pembagi hari kalender bulan berjalan, bukan bulan berikutnya, sesuai teks. Maret memakai pemakaian Maret.
9. **`L3.OPS62.HPP_PER_TON`.** Pembagi memakai ton ditagih kanal umum dan berbahaya di kedua jalur; pembilang termasuk beban menganggur kedua engine, penyisihan, dan biaya material.
10. **Persentase di pos rincian** (`OKUPANSI_TOTAL`, `UTIL_ARMADA`) ditulis sebagai pecahan, mengikuti KONTRAK.
11. **Basis upah.** Atribut `anggota.csv` yang dipakai; isian `BASIS_UPAH_FASILITAS` isinya sama.

Paling berisiko: butir 1 sampai 4 (penyajian akun) dan butir 9.

## C. Kebijakan yang diikuti apa adanya, tetapi perlu diketahui pembaca

1. Aset kontrak tidak mengurangi piutang (K-19a), jadi sebagian pendapatan tonase tercatat di keduanya.
2. Piutang klaim Februari 28.928.571 lebih besar dari klaimnya, 27.000.000, karena 30 hari dibagi 28 hari (K-122).
3. Saldo pembuka uang muka 1,3 miliar tidak pernah berkurang (K-18).
4. Trip Februari kanal umum memuat 560 ton minimum tagih yang tidak ada fisiknya (K-150), jadi biaya angkut Februari ikut terangkat.
5. Pemakaian bahan olah E5 tidak punya akun beban di TB (O.2). Jumlah akun laba rugi karena itu berbeda dari laba bersih sebesar pemakaian bahan olah kumulatif.

## D. Isian yang tidak dipakai hitungan

Pembanding atau memo menurut KEBIJAKAN: `L2.E5.HC_HARIAN`, `L2.E5.JAM_ORANG_HARI`, `L2.E6.HC_HARIAN`, `L3.OPS62.KAP_MUATAN_TON`. Penanda jenis yang sudah tersirat di struktur skrip: `L1.1.STATUS`, `L1.12.JENIS`, `L1.12.TUJUAN_SEWA`, `L3.OPS62.KELOMPOK_INPUT_ARMADA`, `L3.OPS62.BASIS_UPAH_FASILITAS`. `L2.E6.PORSI_ENERGI` tidak berpengaruh karena skenario kosong.

## E. Yang dilewati dan yang tidak teruji

- Pos yang dilewati: tidak ada di `POS-LAPORAN.csv` dan `POS-RINCI.csv`. Di akun TB hanya `ELIMINASI` dan `MAP`.
- Tidak teruji oleh masukan ini: skenario (K-08), valas, kapasitas yang mengikat, pembelian minimal nol, pelunasan revolver dan bunganya, plafon revolver, bonus dibayar, bulan aktual, laba pajak negatif, dan batas penyusutan truk serta docking.

## F. Pemeriksaan sendiri

71 butir bernilai tepat nol (65 di `hitung.py`, 6 kontrol TB di `tulis.py`): neraca tiap bulan, kas awal + arus bersih, kas metode langsung lawan tidak langsung, mutasi saldo bahan, docking, truk, uang muka, jaminan, titipan, provisi, PPN, pool habis teralokasi ditambah menganggur di kedua engine, dan pembagian upah. Daftar id, dimensi, dan jumlah baris juga dicocokkan dengan berkas POS dan AKUN.
