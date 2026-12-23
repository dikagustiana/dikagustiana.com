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
6. **Pelepasan truk (K-125).** Nilai buku per unit memakai saldo akhir Februari, dan truk yang dilepas tidak disusutkan di Maret (K-124 revisi 10): penyusutan kelas itu 85 juta.
7. **Nilai kini sewa (K-64).** Anuitas di muka: Σ 45.000.000 ÷ 1,01^n untuk n = 0 sampai 23.
8. **Target stok (K-26, K-118).** Pembagi hari kalender bulan berjalan, bukan bulan berikutnya, sesuai teks. Maret memakai pemakaian Maret.
9. **`L3.OPS62.HPP_PER_TON`.** Pembagi memakai ton ditagih kanal umum dan berbahaya di kedua jalur; pembilang termasuk beban menganggur kedua engine, penyisihan, dan biaya material.
10. **Persentase di pos rincian** (`OKUPANSI_TOTAL`, `UTIL_ARMADA`) ditulis sebagai pecahan, mengikuti KONTRAK.
11. **Basis upah.** Atribut `anggota.csv` yang dipakai; isian `BASIS_UPAH_FASILITAS` isinya sama.

Paling berisiko: butir 1 sampai 4 (penyajian akun) dan butir 9.

## C. Kebijakan yang diikuti apa adanya, tetapi perlu diketahui pembaca

1. Aset kontrak tidak mengurangi piutang (K-19a), jadi sebagian pendapatan tonase tercatat di keduanya.
2. (Tidak berlaku sejak revisi 11, lihat bagian H.) Piutang klaim Februari dulu lebih besar dari klaimnya; kini dibatasi 27.000.000.
3. Saldo pembuka uang muka 1,3 miliar tidak pernah berkurang (K-18).
4. Trip Februari kanal umum memuat 560 ton minimum tagih yang tidak ada fisiknya (K-150), jadi biaya angkut Februari ikut terangkat.
5. Akun HPP hanya berisi pemakaian bahan olah E5 (O.2, revisi 11), walaupun namanya "Beban pokok penjualan – per produk". Beban pokok laporan tidak bisa dibaca dari akun itu.

## D. Isian yang tidak dipakai hitungan

Pembanding atau memo menurut KEBIJAKAN: `L2.E5.HC_HARIAN`, `L2.E5.JAM_ORANG_HARI`, `L2.E6.HC_HARIAN`, `L3.OPS62.KAP_MUATAN_TON`. Penanda jenis yang sudah tersirat di struktur skrip: `L1.1.STATUS`, `L1.12.JENIS`, `L1.12.TUJUAN_SEWA`, `L3.OPS62.KELOMPOK_INPUT_ARMADA`, `L3.OPS62.BASIS_UPAH_FASILITAS`. `L2.E6.PORSI_ENERGI` tidak berpengaruh karena skenario kosong.

## E. Yang dilewati dan yang tidak teruji

- Pos yang dilewati: tidak ada di `POS-LAPORAN.csv` dan `POS-RINCI.csv`. Di akun TB hanya `ELIMINASI` dan `MAP`.
- Tidak teruji oleh masukan ini: skenario (K-08), valas, kapasitas yang mengikat, pembelian minimal nol, pelunasan revolver dan bunganya, plafon revolver, bonus dibayar, bulan aktual, laba pajak negatif, dan batas penyusutan truk serta docking.

## F. Pemeriksaan sendiri

71 butir bernilai tepat nol (65 di `hitung.py`, 6 kontrol TB di `tulis.py`): neraca tiap bulan, kas awal + arus bersih, kas metode langsung lawan tidak langsung, mutasi saldo bahan, docking, truk, uang muka, jaminan, titipan, provisi, PPN, pool habis teralokasi ditambah menganggur di kedua engine, dan pembagian upah. Daftar id, dimensi, dan jumlah baris juga dicocokkan dengan berkas POS dan AKUN.

## G. Revisi 10

Kunci dan skrip sebelum revisi disimpan di `/home/claude/skenario_ops62/kunci/lama9/`. Masukan tidak disentuh.

**K-nn yang diubah di hitungan:** K-124 (dasar penyusutan pembuka × (1 − porsi unit dilepas), cicilan pembelian baru dikurangi perolehan yang ikut dilepas), K-138 (overhead tunai E6 tanpa uang jalan; mengalir ke K-66, K-81, K-92), dan O.1 (`L3.OPS62.HARI_PIUTANG`, pos baru). Angka penanda di bagian akhir `hitung.py` diganti dengan yang tercetak di KEBIJAKAN sekarang; penanda hanya dibandingkan, tidak dipakai menghitung, dan semuanya cocok.

**Pos kunci yang berubah (baru − lama; Januari / Februari / Maret, rupiah):**

| Pos | Januari | Februari | Maret |
|---|---:|---:|---:|
| Pembelian non-bahan | −99.560.216 | −80.624.957 | −110.978.066 |
| PPN masukan | −9.856.462 | −7.981.870 | −10.986.828 |
| Setoran PPN | 0 | 9.856.462 | 0 |
| Saldo PPN | 9.856.462 | 7.981.871 | 18.968.700 |
| Utang lain-lain (saldo turun) | −88.239.257 | −79.113.240 | −98.358.785 |
| Akrual (saldo turun) | −19.269.719 | −17.276.777 | −21.479.625 |
| Liabilitas modal kerja | −97.652.515 | −88.408.146 | −99.769.712 |
| Arus kas operasi | −97.652.514 | 9.244.369 | −12.461.566 |
| Kas akhir | −97.652.514 | −88.408.146 | 0 |
| Rekening koran | 0 | 0 | 100.869.712 |
| Penyusutan dan beban pokok | 0 | 0 | −5.000.000 |
| Laba sebelum pajak | 0 | 0 | 5.000.000 |
| Pajak kini dan utang PPh | 0 | 0 | 1.100.000 |
| Laba bersih dan ekuitas | 0 | 0 | 3.900.000 |
| Jumlah aset | −97.652.515 | −88.408.146 | 5.000.000 |

Jumlah-jumlah dan akun TB yang memuat pos itu ikut bergerak. Di pos rinci: `PENY_UNIT` dan `HPP` truk umum −5.000.000 dan `ASET_UNIT_SALDO` truk umum +5.000.000 di Maret; `HPP_PER_TON` Maret −390,47; `HARI_PIUTANG` baru 35,597206; 34,679017; 33,929386.

**Tafsiran baru:** pembagi hari piutang memakai layanan (retainer dan surcharge) semua kanal, termasuk kanal material bila berisi. Potongan cicilan pembelian baru memakai umur manfaat di bulan lepas; umur di masukan sama di semua bulan.

**Tidak teruji masukan ini:** pengurangan cicilan pembelian baru karena pelepasan, batas nolnya, dan batas nilai buku. Cabang itu dicoba di memori dengan pelepasan rekaan (masukan tidak diubah): hasilnya sama dengan hitungan langsung dan semua pemeriksaan tetap nol.

**Pemeriksaan:** kas metode langsung kini membayar uang jalan terpisah, tanpa PPN dan utang. 71 butir tetap tepat nol.

**Independensi:** KEBIJAKAN dan daftar revisi yang dibaca memuat angka penanda baru. Isi berkas terlarang tidak dibaca. Satu perintah `wc` atas `*.md` di folder paket menampilkan jumlah baris `CATATAN-PAKET.md` dan `SELISIH.md`, dan `ls` menampilkan nama berkas; isinya tidak ditampilkan.

## H. Revisi 11

Kunci dan skrip sebelum revisi disimpan di `/home/claude/skenario_ops62/kunci/lama10/`. Masukan tidak disentuh (md5 kelima berkas sama).

**Yang diubah di hitungan:** K-122 (piutang klaim dua bagian, masing-masing dibatasi); akun HPP = pemakaian bahan olah kumulatif; akun baru KAPITALISASI_BUNGA nol; K-17 (batas utang kontraktor, laten).

**Pos laporan yang berubah (baru − lama; Januari tidak berubah):**

| Pos | Februari | Maret |
|---|---:|---:|
| Kas akhir | 1.928.571 | 0 |
| Aset modal kerja | −1.928.572 | 0 |
| Arus kas operasi dan arus kas bersih | 1.928.571 | −1.928.571 |

Selisih satu rupiah di aset modal kerja berasal dari pembulatan masing-masing angka. Jumlah aset, liabilitas, laba, dan revolver tidak berubah. `kunci_rinci.csv` tidak berubah satu baris pun.

**Akun TB (Januari / Februari / Maret):** HPP 434.803.950 / 777.521.700 / 1.258.803.319 (dulu nol). KAPITALISASI_BUNGA 0 / 0 / 0 (baru). ARM_PIUTANG_KLAIM 0 / 27.000.000 / 0 (Februari dulu 28.928.571). KAS Februari ikut kas akhir. Akun lain sama dengan kunci lama.

**Kontrol TB:** jumlah akun neraca nol, dan jumlah akun laba rugi tanpa IDLE + laba bersih kumulatif nol, di ketiga bulan, tanpa penyesuaian. Seluruh 71 butir pemeriksaan tetap tepat nol.

**Tidak teruji masukan ini:** bagian (b) K-122 (30 hari tidak melebihi 31 hari di Maret, jadi nol) dan batas utang kontraktor K-17. Aturan kontraktor ditulis di skrip, tetapi skrip berhenti bila biaya konstruksi diisi karena hitungan konsesi lainnya tidak ada.

**Tafsiran:** di bagian (b), hari klaim yang dipakai adalah isian bulan berjalan, bukan isian bulan terjadinya klaim. Isian sama di semua bulan, jadi tidak teruji.

**Independensi:** KEBIJAKAN dan daftar revisi memuat angka penanda baru (piutang klaim dan kas sebelum revolver Februari). Angka itu hanya dibandingkan sesudah hitungan jalan, dan cocok. Isi berkas terlarang tidak dibaca; `ls` atas folder paket menampilkan nama berkasnya.
