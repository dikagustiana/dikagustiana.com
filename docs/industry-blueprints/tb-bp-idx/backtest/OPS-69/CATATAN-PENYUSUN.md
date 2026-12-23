# CATATAN PENYUSUN: kunci OPS-69 (E10 + E5, REKAAN)

Penyusun kunci bekerja dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-69, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv` OPS-69 (dibaca apa adanya, tidak diubah), dan pola OPS-40 (`KEBIJAKAN.md`, `KUNCI.md`, `CATATAN-PENYUSUN.md`, `kunci.csv`, `skenario_ops40/hitung.py`, `tulis.py`, `kunci_md.py`). Skrip: `/home/claude/skenario_ops69/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Menurut TAMBAHAN-KUNCI-G, butir kartu "hasilkan masukan" dan "syarat skenario" tidak berlaku: masukan sudah ditetapkan, dan bagian P kebijakan tidak memuat syarat bernomor.

## A. Pengakuan soal independensi

1. Tidak ada registry, isi `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/` (termasuk BP-SKEMA.md), `kartu/`, `specs56/`, folder `keluaran*`, `hasil.csv`, `TEMUAN-KEBIJAKAN.md`, `CATATAN-PENULIS.md`, `CATATAN-PAKET.md`, `uji_*.py`, `bandingkan.py`, atau `banding_rinci.py` yang dibuka, dicari, atau dijalankan. Tidak ada berkas `.xlsx` yang dibuka dan tidak ada yang dibaca di `/tmp`. Tidak ada mesin hitung yang dijalankan selain skrip saya.
2. **Pelanggaran kecil yang harus diakui:** satu perintah `wc -l /home/claude/backtest/OPS-40/*.md *.csv` (untuk melihat ukuran berkas contoh) ikut menghitung baris `OPS-40/SELISIH.md`, `OPS-40/MUTASI.csv`, `OPS-40/banding.csv`, dan `OPS-40/banding_rinci.csv`. Yang tampil hanya nama berkas dan jumlah barisnya; isinya tidak ditampilkan dan tidak dibaca.
3. `ls /home/claude/skenario_ops69/` (untuk memastikan folder `kunci/` belum ada) memperlihatkan **nama** `tulis_masukan.py`; isinya tidak dibuka.
4. BP-SKEMA §1–§3 disebut kebijakan sebagai bacaan pendamping, tetapi berada di folder terlarang, jadi tidak dibaca.

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **K-222, tagihan terbit E10 (paling berisiko).** Daftar enam langkah (pendapatan neto − diakui prabayar − kedaluwarsa − kenaikan belum ditagih + kenaikan aktivasi − kenaikan aset bundel) dan kalimat "hasilnya sama dengan: berulang × (1 − porsi prabayar) − kenaikan belum ditagih + aktivasi ditagih + perangkat ditagih" **tidak sama**: karena pendapatan berulang sudah dikurangi realisasi aset bundel (K-216), daftar enam langkah menghasilkan rumus kedua **ditambah realisasi bundel** (± Rp50–60 jt per bulan untuk paket TV). Dipakai **daftar enam langkah** (dianggap rumus; kalimat kedua dianggap ringkasan yang lupa realisasi). Alasan tambahan: hanya versi ini yang membuat kas metode langsung (tagihan + kas prabayar dikurangi kenaikan piutang) sama dengan kas metode tidak langsung. Terpengaruh: `L2.E10.TAGIH`, piutang kanal TV, PPN keluaran, saldo PPN, cadangan dan beban kerugian piutang, beban penjualan, laba, pajak, kas, neraca. Bila mesin memakai kalimat kedua, selisih awal ada di `L2.E10.TAGIH` TV sebesar realisasi bundel.
2. **K-220/K-210, dasar pendapatan diakui prabayar.** Diakui = pendapatan berulang (sesudah diskon, SLA, **dan realisasi bundel**) × porsi prabayar, mengikuti teks K-210 dan K-216 apa adanya.
3. **K-103, pengukuran kembali imbalan kerja.** "Penyesuaian pengukuran kembali" dipakai sebagai **pengurang** sebesar kerugian pengukuran kembali (sama dengan + OCI), seperti OPS-40 yang sudah cocok, supaya kenaikan liabilitas nonkas tidak menjadi kas. Terpengaruh: `AK_OPERASI` Maret (Rp20 jt).
4. **K-25, porsi garis lurus hak frekuensi.** Faktor = 1 ÷ sisa masa izin bulan itu (96, 95, 94), atas (saldo bulan lalu + penambahan bulan itu). Hasilnya kebetulan rata Rp112,5 jt per bulan.
5. **K-18, masa pembayaran di muka.** Masa dibaca dari `MASA_MUKA_E5` pada bulan penerimaan (isian `*` = 3). Penerimaan Februari diisi 0 sehingga tidak menimbulkan cicilan.
6. **K-21, okupansi total.** Detik dan paket dijumlah lurus (279.024 dan seterusnya), sesuai teks. Faktor serap E5 Februari 0,881841.
7. **K-25b, dasar bagi hasil.** Pendapatan neto E5 semua kanal sebelum eliminasi (termasuk 25% lisensi yang dipasok ke platform); porsi dikaitkan = 1.
8. **K-29 pool 3 dan K-231 pool 4.** Berisi penyusutan aset register PABRIK **ditambah** penyusutan aset hak guna gedung studio (tujuan PABRIK, mulai Februari) × porsi biaya bersama.
9. **K-65, biaya dibayar di muka.** `SISA_MASA_AWAL` kosong, jadi saldo pembuka Rp150 jt ÷ masa manfaat 12 = Rp12,5 jt per bulan, ditambah Rp600 jt ÷ 12 sejak Januari.
10. **K-215, perangkat per pelanggan baru dan harga alokasi.** Indeks isian `PERANGKAT_BARU_E10` adalah `o,v`, `KOMITMEN_KONTRAK_E10` dan `SSP_BERULANG_E10` per `o`, `SSP_PERANGKAT_E10` per `v`. Perangkat bundel diserahkan per (o,c) = pelanggan baru (o,c) × perangkat per pelanggan baru (o,v) × porsi dijual (v). Harga alokasi TV = 1.990.000 × 850.000 ÷ 2.590.000.
11. **K-228, kebutuhan perangkat bulan berikut.** Target stok Januari dan Februari memakai perangkat dijual bulan berikutnya; Maret memakai Maret (K-03).
12. **K-229, sewa transponder.** Dipakai bentuk akhir yang dinyatakan kebijakan: transponder × porsi paket × sewa per transponder × (1 + skenario bahan), tanpa indeks; tidak bergantung pelanggan.
13. **K-230/K-234, utilisasi.** Satu segmen; beban segmen = Σ pelanggan ditagih × muatan × porsi segmen. Faktor serap E10 Maret 0,896105 karena kapasitas naik ke 520.000.
14. **K-80/K-90, kanal mitra lisensi.** Dasar piutang dan PPN = pendapatan neto × (1 − 25%); aset kontrak E5 hanya kanal agensi (hari belum bernota hanya diisi untuk agensi) dan tidak mengurangi piutang.
15. **K-96, saldo PPN dan PPh bertanda.** Keduanya seluruhnya di liabilitas modal kerja (utang PPh Maret negatif −629 jt mengurangi liabilitas, tidak dipindah ke aset). Berbeda dari OPS-40 (yang memisah positif/negatif); ini butir † yang dibaca ulang.
16. **Baris `AKUN:`.** Debit positif, kredit negatif (pola `tb_awal.csv` dan OPS-40). Akun neraca = saldo akhir; `UTANG_PPN` = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif) dan `PPN_MASUK` = PPN masukan kumulatif; `UTANG_PPH` = −(saldo awal + pajak kini kumulatif − PPh 29 kumulatif) dan `PPH25` = angsuran kumulatif (KONTRAK butir 9). `UM_JUAL` = pendapatan diterima di muka E5 (+ uang muka pelanggan lapis umum, nol); `K14_LIAB_MUKA` = saldo prabayar E10; `K17_UTANG_PEMBERI` = utang bagi hasil; `K17_LIAB_KONSESI` = liabilitas konsesi (POS-SALDO). Akun laba rugi = kumulatif sejak Januari menurut tabel O.3, tanpa eliminasi; `IDLE` di samping akun sifat biayanya; `LAIN_LAIN` = input lain-lain + uang jaminan dipotong (kredit); `PAJAK_TANGGUHAN` = manfaat (negatif). Akun yang O.3 nyatakan nol ditulis 0. Pemeriksaan: jumlah semua baris `AKUN:` − saldo laba awal + dividen − `IDLE` = 0 sampai pembulatan (sisa 2, −1, 0 rupiah).
17. **Kombinasi dimensi tanpa isian** (paket × kanal lain, tipe × kanal lain) ditulis di `kunci_rinci.csv` sebagai baris 0, seperti OPS-40.

## C. Syarat P yang tidak terpenuhi

Bagian P OPS-69 tidak memuat syarat skenario bernomor (TAMBAHAN-KUNCI-G butir 3c). Semua pembagi yang "tidak dijaga" bernilai tidak nol pada masukan ini (okupansi normal 0,7; jam orang; masa di muka 3; sisa masa izin; sisa penayangan; umur pelanggan 48/20; SSP 2.590.000 dan 1.438.000; umur dekoder 60; umur PL 36; jam operasi 4.000; utilisasi normal 0,8; hari kalender). Tidak ada yang dilanggar.

## D. Pos yang dilewati

Tidak ada. Semua 41 pos POS-LAPORAN × 3 bulan dan semua 39 pos POS-RINCI dihitung. Pos memo bagian O.2 tidak masuk kunci (sesuai kebijakan).

## E. Pemeriksaan sendiri (semua nol)

Neraca pembuka seimbang dengan saldo laba `saldo_awal.csv`; `tb_awal.csv` berjumlah nol; aset = liabilitas + ekuitas tiap bulan; kas akhir = kas awal + arus kas bersih; kas metode tidak langsung = kas metode langsung; mutasi tiap saldo engine menutup (diterima di muka, jaminan, hak, liabilitas konsesi, utang bagi hasil, konten, prabayar, pelanggan, perangkat Rp, nilai buku dekoder, garansi, pungutan); pool E5 dan E10 habis teralokasi + menganggur; bagian mengikuti kegiatan habis; biaya bersama habis terbagi ke dua engine; penjualan internal = biaya pasokan; id isian/saldo_awal/kunci/kunci_rinci sesuai daftar; TB akhir menutup sampai pembulatan.

## F. Cabang yang tidak teruji oleh masukan ini

Rekening koran (kas tidak pernah di bawah Rp4 M), permintaan pro rata dan ditolak, minimum di atas kapasitas, skenario L1.17, valas selain harga dekoder, pengiriman/komisi/listing lapis umum, kapitalisasi dan riset E10, lisensi dan kompensasi tarif E10, porsi internal E10, batas nol kas prabayar, PPN lebih bayar, upah harian E5, blok konsesi lain (K-25c), bahan E5.

## G. Yang belum selesai

Tidak ada.
