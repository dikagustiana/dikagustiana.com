# CATATAN PENYUSUN: kunci OPS-49 (REKAAN, revisi 11)

Skrip: `/home/claude/skenario_ops49/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. `masukan/` dibaca apa adanya dan tidak diubah.

## A. Independensi

1. Yang dibaca: kartu, arahan, bagian "Untuk PENYUSUN KUNCI" di TAMBAHAN-KUNCI-G (judul bagian lain terlihat, isinya tidak), KONTRAK, KEBIJAKAN dan lima daftar OPS-49, `masukan/`, serta contoh OPS-40 yang diizinkan. Tidak ada registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `mandor/`, `keluaran*`, `hasil.csv`, atau berkas terlarang lain yang dibuka. BP-SKEMA disebut kebijakan tetapi berada di folder terlarang, jadi tidak dibaca.
2. **Batas independensi yang perlu diketahui.** KEBIJAKAN memuat banyak angka hasil per bulan (tabel K-16, beban pokok, PPh, kas sebelum rekening koran, dan lain-lain). Saya sudah melihatnya sebelum menghitung. Angka itu tidak dipakai sebagai sumber; Pada kunci pertama 165 di antaranya dibandingkan sesudah hitungan jadi dan semuanya cocok sebatas pembulatan tulisannya; pada revisi 10, 163 angka (lihat E). Kecocokan ini hanya berarti bahwa hitungan sama dengan angka di dokumen, bukan bukti terpisah bahwa angka dokumen benar.
3. Lapis umum mengikuti pola `skenario_ops40/hitung.py`, ditulis ulang dan disesuaikan dengan butir bertanda †.

## B. Tafsiran yang dipakai

1. **Pajak lebih bayar dan pajak tangguhan (K-84, K-85, K-95, K-96).** Bertanda penuh di satu sisi: utang PPh negatif mengurangi liabilitas modal kerja, tidak pindah ke aset. Ini berbeda dari OPS-40. Terpengaruh: `MK_ASET`, `MK_LIAB`, `TOTAL_ASET`, `TOTAL_LIAB` Februari dan Maret; kas dan laba tidak.
2. **K-18, uang muka E5.** "Dibagi rata" dibaca sebagai penerimaan ÷ masa pada bulan penerimaan. Saldo pembuka 40 juta tetap utuh.
3. **K-26 dan K-124, "bulan berikut".** Pemakaian bulan berikut memuat susut dan pekerjaan ulang bulan berikut itu (reagen, obat, BMHP). Pembaginya hari kalender bulan berjalan.
4. **K-112, layanan ditolak.** Dikurangkan dari permintaan sebelum semua hitungan. Layanan tanpa tagihan tidak masuk pembagi tarif rata-rata jasa medis (K-127), tetapi masuk pengalinya.
5. **K-120, jam ulang, mutu, dan tunggu.** Ketiga porsi dijumlah lurus atas jam layanan dikerjakan, tidak dikalikan satu sama lain.
6. *(K-134 dihapus di revisi 10; tafsirannya tidak berlaku lagi.)*
7. **K-64, nilai kini sewa.** Memakai pembayaran bulan mulai (25 juta) untuk 24 bulan, walaupun pembayaran hanya diisi Februari dan Maret.
8. **K-85.** Isian saldo pajak tangguhan per bulan dipakai sebagai saldo akhir bulan; saldo pembuka dari `saldo_awal.csv`.
9. **Akun TB (O.2).** Ditulis 145 akun, termasuk yang nol di ketiga bulan; `KAPITALISASI_BUNGA` tidak ditulis (lihat F). `UTANG_PPH` = −(utang PPh bertanda + `PPH25`), jadi pelunasan PPh 29 mengurangi `UTANG_PPH`. `SALDO_LABA` sudah memuat laba tahun berjalan, sehingga jumlah semua akun neraca nol dengan sendirinya.
10. **Pos rincian.** Semua kombinasi anggota ditulis, termasuk yang nol (misalnya standar × asuransi).

## C. Kejanggalan akuntansi (dihitung menurut kebijakan, tidak dibetulkan)

1. **PPN masukan tidak dapat dikreditkan hilang dari laporan (K-81).** Porsi kredit nol dan PPN itu tidak ditambahkan ke persediaan, beban, aset, atau utang. Pada praktiknya PPN ini tetap dibayar dan menjadi biaya atau harga perolehan. Kalau pemasoknya memungut PPN, beban, belanja modal (8 miliar), dan utang di sini terlalu rendah.
2. **Aset kontrak E5 tidak mengurangi piutang (K-19a).** Pendapatan kamar yang belum bernota tercatat di aset kontrak dan di piutang sekaligus. Di E8 pengurangannya dilakukan (K-116).
3. *(Utang gaji ganda K-56 dan K-134: sudah hilang di revisi 10.)*
4. **Saldo pembuka uang muka E5 40 juta tidak pernah diakui (K-18)**, sedangkan saldo pembuka uang muka E8 langsung diakui (K-116).
5. **Jam perawat intensif dibayar dua kali (K-52).** Seluruh jamnya dibayar harian di atas gaji bulanan 150 orang yang tidak dikurangi.
6. **Jasa visite 55% dipikul E8 (K-153)**, sebagian menjadi beban tenaga menganggur, padahal visite hanya terjadi di bangsal. Akibatnya beban pokok visite nol dan margin per engine bergeser. Total laporan tidak berubah.
7. **Jasa medis diindeks inflasi padahal tarifnya tidak (K-127)**, dan jasa visite diindeks upah. Porsi efektif terhadap pendapatan jadi naik di atas persen yang diisi.
8. **Tenaga menganggur dihitung dari seluruh SDM LANGSUNG (K-133)**, termasuk perawat bangsal, padahal porsi terserap hanya mengukur tiga peran E8 (46% orang).
9. **Dasar jasa medis adalah pendapatan kotor** sebelum potongan dan selisih klaim, jadi dokter tidak ikut menanggung klaim yang ditolak.
10. **Penyebut berbeda (K-120):** utilisasi peran penentu tanpa lembur, porsi terserap dengan lembur. Diikuti persis.
11. **Lebih bayar PPh disajikan sebagai liabilitas negatif** (Februari −211,8 juta; Maret −549,0 juta), sehingga jumlah liabilitas dan jumlah aset lebih rendah sebesar itu daripada penyajian bruto.
12. **Rekening koran ditarik 3,63 miliar di bulan yang sama dengan dividen 2,5 miliar** dan PPh 29 300 juta sementara PPh sudah lebih bayar. Ini isi skenario, bukan salah hitung.
13. **Hari utang bahan 35 dan hari piutang di atas satu bulan** dikalikan nilai satu bulan saja, jadi saldonya melebihi transaksi sebulan (diizinkan K-90).

## D. Yang dilewati dan yang tidak teruji

1. Tidak ada akun, pos laporan, atau pos rincian yang dilewati. `ELIMINASI` dan `MAP` ditulis nol (lihat E.3); `HPP` berisi sejak revisi 11 (lihat F).
2. Pos memo O.3 tidak ditulis karena tidak masuk kunci. Isian `HC_HARIAN` dan `JAM_ORANG_HARI` E5 tidak dipakai (hanya pembanding, K-23a).
3. Tidak teruji oleh masukan ini: skenario L1.17, PPN tidak nol, valas, blok K-17 dan K-115, batas plafon rekening koran, pelunasan rekening koran, bunga rekening koran, pembelian yang dibatasi nol, liabilitas kontrak yang tersisa, bulan AKTUAL, dan eliminasi antar-engine.
4. `KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv`; ia bukan hitungan kedua. Pemeriksaan yang memakai jalan berbeda hanya kas metode langsung, beban pokok menurut sifat, dan kontrol TB.

## E. Revisi 10

Skrip dan kunci sebelum revisi disimpan di `/home/claude/skenario_ops49/kunci_sebelum_rev10/`.

1. **Yang diubah di hitungan.** K-134, K-96, K-155: utang gaji engine E8 dibuang dari liabilitas modal kerja dan arus kas. K-116, K-80: dasar PPN E8 = dasar tagihan + uang muka kontrak diterima (PPN tetap nol). O.1: `L2.E8.UTANG_GAJI` diganti `L2.E8.IF_DASAR_PPN`. O.2: `K8_HPP` = biaya bahan layanan, `KAPITALISASI_BIAYA` nol, `K8_UTANG_GAJI` dibuang, dan kontrol TB kini hanya ditambah pemakaian bahan bangsal. Pemeriksaan baru: mutasi utang PPh dan PPN, dan `tb_awal` lawan `saldo_awal` per akun. K-115, K-71, dan P(b) tidak mengubah hitungan.
2. **Pos yang berubah (Rp, baru dikurangi lama).** Laba rugi tidak berubah.

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| `L1.15.KAS`, `AKUN:KAS` | −91.449.161 | −108.783.372 | 0 |
| `L1.15.TOTAL_ASET` | −91.449.161 | −108.783.371 | 0 |
| `L1.15.MK_LIAB` | −116.449.161 | −133.783.371 | −121.242.395 |
| `L1.15.TOTAL_LIAB` | −116.449.161 | −133.783.371 | −25.000.000 |
| `L1.13.SALDO_LABA`, `L1.15.EKUITAS` | +25.000.000 | +25.000.000 | +25.000.000 |
| `L1.15.AK_OPERASI` | −91.449.161 | −17.334.210 | +12.540.977 |
| `L1.15.AK_PENDANAAN` (tarikan rekening koran) | 0 | 0 | +96.242.395 |
| `L1.15.ARUS_KAS_BERSIH` | −91.449.161 | −17.334.210 | +108.783.372 |
| `AKUN:SALDO_LABA` | −25.000.000 | −25.000.000 | −25.000.000 |
| `AKUN:UTANG_BANK` | 0 | 0 | −96.242.394 |

   Baris baru: `AKUN:K8_HPP` 1.968.247.640; 3.526.634.244; 5.755.471.942 (kumulatif), `AKUN:KAPITALISASI_BIAYA`, `AKUN:HPP`, `AKUN:ELIMINASI`, `AKUN:MAP` (nol), dan `L2.E8.IF_DASAR_PPN`. Beda satu rupiah antarbaris berasal dari pembulatan.
3. **Tafsiran berisiko** *(untuk `HPP` diganti revisi 11, lihat F)*. KEBIJAKAN O.2 menyatakan `HPP`, `ELIMINASI`, dan `MAP` tidak muncul di TB, sedangkan pesan mandor meminta semua akun di `AKUN-TB.csv`. Ketiganya ditulis **nol** (tidak ada arus). Bila pembanding melaporkan ketiganya sebagai tidak ditemukan di hasil, itu beda penyajian, bukan beda angka.
4. **Angka penanda.** 163 angka di KEBIJAKAN cocok. Tiga angka K-71 yang baru di skrip diperbarui dari KEBIJAKAN **sesudah** hitungan menghasilkan nilai yang sama; saat itu pembanding masih memuat angka lama dan memang melaporkan beda.
5. **Kejanggalan baru** *(sudah hilang di revisi 11, lihat F)*. `K8_HPP` bernama beban pokok tetapi hanya berisi bahan layanan, sedangkan bahan bangsal tetap tidak punya akun beban. Jadi TB saja tidak cukup untuk menurunkan laba bersih; pemakaian bahan E5 harus ditambahkan dari luar.

## F. Revisi 11 (jenis `tb`)

1. **Yang diubah di hitungan.** Hanya O.2 (dengan K-24 dan K-27): `AKUN:HPP` = pemakaian bahan bangsal × harga rata-rata, untuk keempat kamar dan tindakan keperawatan, kumulatif. Cara hitung bahan sendiri tidak berubah. K-17 tidak menghasilkan angka.

| Baris | Januari | Februari | Maret |
|---|---|---|---|
| `AKUN:HPP` lama | 0 | 0 | 0 |
| `AKUN:HPP` baru | 590.284.000 | 995.382.000 | 1.696.878.785 |

2. Kontrol sesudah perubahan, tepat nol dalam pecahan penuh di ketiga bulan: (a) jumlah akun neraca; (b) jumlah akun laba rugi + laba bersih kumulatif − `IDLE` − `K8_BENCH`; (c) `HPP` − (saldo pembuka `PERS_BAHAN` + pembelian sejak Januari − saldo `PERS_BAHAN` akhir). Ketiganya kini menjadi syarat di `tulis.py`. Pemakaian bahan bangsal tidak lagi ditambahkan dari luar pada kontrol (b).
3. **Bukti pos lain tidak berubah.** Dibandingkan baris demi baris: `kunci.csv` 558 baris, hanya tiga baris `AKUN:HPP` di atas yang berbeda; `kunci_rinci.csv` sama byte demi byte. Salinan kunci dan skrip sebelum revisi: `/home/claude/skenario_ops49/kunci/lama10/`. Sebelum diubah, skrip lama berhenti di pemeriksaan daftar akun karena `KAPITALISASI_BUNGA` baru masuk `AKUN-TB.csv`, jadi pengulangan kunci lama tidak dicoba; perbandingan di atas yang menjadi buktinya. Pembanding: `/home/claude/skenario_ops49/kunci/banding_lama10.py`.
4. **Tidak ditulis:** `KAPITALISASI_BUNGA`, akun baru yang nol di ketiga bulan. `ELIMINASI` dan `MAP` tetap nol seperti kunci lama. Tidak ada tafsiran baru yang berisiko.
