# CATATAN PENYUSUN: kunci PRD-72 (E11 penjualan unit properti + E5 sewa ruang), REKAAN

Bahan: `KONTRAK.md`, `KEBIJAKAN.md` PRD-72, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv` (dibaca saja, tidak diubah), dan pola lapis umum `skenario_ops40/hitung.py`, `tulis.py`, `kunci_md.py`, `backtest/OPS-40/CATATAN-PENYUSUN.md`, `OPS-40/kunci.csv`. Skrip: `/home/claude/skenario_prd72/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (dijalankan dengan `python3 -I`).

## A. Independensi

1. Tidak ada berkas terlarang yang dibuka, dicari, atau dijalankan: tidak ada `registry-*.csv`, `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `kartu/`, `specs56/`, `CATATAN-PAKET.md`, keluaran mesin, atau isi `/tmp`. Tidak ada mesin hitung yang dijalankan.
2. Dua perintah `ls` memperlihatkan **nama** berkas `tulis_masukan.py` (satu di `backtest/PRD-72/masukan/`, satu di `skenario_prd72/`). Isinya tidak dibuka. Satu `ls -la` pemeriksaan akhir atas `backtest/PRD-72/*.md` juga memperlihatkan nama `CATATAN-PAKET.md` (isinya tidak dibuka).
3. BP-SKEMA §1–§3 ada di folder terlarang, jadi tidak dibaca; semua tafsiran murni dari teks KEBIJAKAN.
4. Sesuai TAMBAHAN-KUNCI-G, `masukan/` tidak dibuat atau diubah dan "syarat skenario" kartu tidak berlaku. Masukan hanya diperiksa: id isian ada di DAFTAR-INPUT, id saldo_awal ada di POS-SALDO, `tb_awal.csv` berjumlah nol dan selaras pos per pos dengan `saldo_awal.csv`, neraca pembuka seimbang (aset 659.714.275.000 = liabilitas 200.969.257.742 + ekuitas 458.745.017.258).

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

### E11
1. **K-132, porsi terjual.** "Jumlah unit terjual kumulatif semua tipe" dibaca sebagai kumulatif **akhir bulan itu** (sesudah pesanan dan batal bulan itu), bukan akhir bulan lalu. Hanya berpengaruh pada kawasan (porsi sepanjang waktu 100%). Bila mesin memakai akhir bulan lalu, bunga potensial kawasan Januari naik sekitar 9 jt. Terpengaruh: `BUNGA_KAP_TOTAL`, pembagian bunga antarproyek, `RE_RP`, `EST_BIAYA`, `BIAYA_UNIT`, beban pokok sepanjang waktu, `KEUANGAN`, laba, pajak.
2. **K-132, saldo akhir bulan lalu.** Dasar kapitalisasi memakai persediaan real estat **Rp** (bagian positif posisi neto, K-128), bukan posisi neto. Di masukan ini posisi neto selalu positif, jadi sama saja.
3. **K-116 / POS-RINCI `PCT_SELESAI`.** Kalimat K-116 hanya berlaku "untuk proyek dengan porsi sepanjang waktu terisi", tetapi POS-RINCI meminta persentase per proyek dan `KUM_TAGIH_K` pembuka diisi untuk ketiga proyek. Persentase dihitung untuk **semua** proyek dengan rumus yang sama (tahap awal 93,6% / 95,3% / 97,7%; tahap lanjutan 8% / 9,2% / 12,6%); bagi proyek titik waktu angka ini tidak memengaruhi apa pun karena dikali porsi 0. Bila mesin menulis 0 untuk proyek titik waktu, selisih hanya di baris `PCT_SELESAI` dua proyek itu.
4. **K-112, serah.** Dihitung persis min(rencana; terjual pra-serah − batal; max(0; PPJB pra-serah − batal); siap serah). Di masukan ini batas yang mengikat selalu rencana serah (tahap awal subsidi 14/10/16, komersial 8/6/9); batas terjual, PPJB, dan siap serah tidak pernah mengikat, jadi cabang itu tidak teruji.
5. **K-118 / K-90, tagihan sisa dan piutang.** Tagihan sisa bulan itu mengurangi posisi kontrak dan menjadi dasar piutang (× (1 − internal) × (1 + porsi kena × 11%) × DSO ÷ hari); tagihan sisa bulan lalu masuk kas diterima (dasar PPN dan PPh final). Kas yang tersirat di arus kas tidak langsung adalah hasil aritmetika itu; tidak ada penyesuaian tambahan. Piutang pembuka rumah tapak (420 jt) adalah angka pembuka, tidak diturunkan dari tagihan sisa pembuka.
6. **K-119.** Posisi kontrak dihitung bergulir dari `NETO_KONTRAK` pembuka; untuk proyek titik waktu diperiksa sama dengan −(uang muka + akresi) terkumpul (lulus semua bulan).
7. **K-121, iuran.** Per proyek × tipe = (diserahkan kumulatif awal + serah) × iuran tipe; apartemen dan ruko tanpa iuran. Iuran bukan pendapatan kelas, tidak menimbulkan piutang, masuk PPN keluaran penuh.
8. **K-130.** Biaya dikapitalisasi bulan itu memakai tanah **masuk** ke pengembangan (bukan pindah ke RE), sesuai kalimat "Perhatikan". Biaya per unit = alokasi ÷ unit rencana (biaya per m² × luas jual).
9. **K-133.** Unit selesai belum terjual dari stok akhir bulan itu; biaya per unit bulan itu.
10. **K-135.** Amortisasi = (aset awal + timbul) × (porsi serah + porsi batal); kawasan (tanpa serah) hanya mengamortisasi bagian batal.
11. **K-137, koreksi fiskal.** = −(pendapatan nominal + akresi dilepas serah − akresi bulan itu − beban pokok properti − garansi − amortisasi komisi), dijumlah semua proyek dan tipe; masuk PKP kumulatif bersama koreksi input.
12. **K-139, basis pool perizinan.** Unit mulai + unit selesai semua tipe proyek itu; di Februari seluruh pool perizinan teralokasi ke tahap awal (13 unit selesai).
13. **K-128.** Garansi, NRV, dan pengelolaan kawasan tidak mengurangi posisi neto RE; cadangan NRV mengurangi persediaan di K-94.
14. **K-143, pendapatan internal.** 5% × pendapatan kelas apartemen dan ruko (termasuk akresi dilepas, yang di masukan ini nol untuk kelas itu); dikurangkan dari pendapatan, beban pokok, dasar PPN masukan, dan dasar utang bahan. Utang usaha bahan menjadi **negatif** setiap bulan (−357,7 jt / −341,8 jt / −616,8 jt) dan disajikan apa adanya di liabilitas modal kerja.

### E5
15. **K-21.** Permintaan tidak pernah melebihi kapasitas; cabang pro rata tidak teruji.
16. **K-17b, K-18.** Amortisasi insentif dan sewa di muka mulai bulan pembayaran/penerimaan; saldo pembuka tidak ikut. Perkantoran: penerimaan Maret Rp3 M bermasa 3, diperhitungkan 1 M di Maret.
17. **K-41.** Komisi lapis umum sewa ritel = 1% × pendapatan neto kelas (sesudah amortisasi insentif, K-16).
18. **K-29 / K-31.** Faktor serap E5 Februari 0,97724 (okupansi 75,25%); tetap tidak terserap seluruh sepuluh pool masuk beban kapasitas menganggur.
19. **Nama pool 10 E5.** Tabel K-29 menyebut "Asuransi gedung", anggota `g` bernama `asuransi operasi`; diperlakukan sebagai pool yang sama (urutan ke-10).

### Lapis umum dan aliran antar-engine
20. **K-142.** Penyusutan PABRIK = aset register PABRIK + hak guna kendaraan proyek (PABRIK), lalu dibagi 65% ke pool 4 E11 dan 35% ke pool 3 E5. LANGSUNG 65% ke pool 1 E11 dan 35% ke upah langsung zona.
21. **K-66, akrual.** Dasar = beban umum tunai + overhead tunai E5 (pool 4–10 penuh termasuk bagian kegiatan + energi langsung) + overhead tunai E11 (pool 5–8 penuh + pengelolaan kawasan), walaupun sebagian overhead E11 dikapitalisasi.
22. **K-81 / K-92.** Dasar non-bahan memasukkan beban penjualan khusus E5 (tunai) dan tidak memasukkan amortisasi komisi E11 (nonkas). Tagihan kontraktor dan properti investasi masuk dasar PPN masukan tetapi tidak masuk utang lain-lain.
23. **K-82, K-84, K-86, K-85.** Saldo PPN dan utang PPh bertanda seluruhnya di liabilitas modal kerja (PPN Februari −91.458; utang PPh Maret −281.807.973). Saldo PPh final selalu positif (utang). Pajak tangguhan bertanda di jumlah aset.
24. **K-83, kepekaan.** PKP kumulatif Februari = −2.740.705 (nyaris nol), sehingga PPh tahun berjalan Februari 0 dan beban Februari −103.596.032. Beda kecil di mana pun pada laba atau koreksi fiskal bisa membuat PPh Februari sedikit positif.
25. **K-103.** Pengukuran kembali imbalan kerja (Maret 5 jt) dikurangkan dari arus kas operasi (pola OPS-40). Rekening koran ditarik 355.497.110 di Maret.
26. **K-63, K-65.** Kendaraan operasional tidak disusutkan di bulan lepas; laba pelepasan 72.916.667. Saldo pembuka biaya dibayar di muka diamortisasi 12 bulan mulai Januari.
27. **K-52.** `L1.9.TARIF_JAM_HARIAN` terisi tetapi kedua zona BULANAN, jadi upah harian nol.

### Baris kunci
28. **`kunci_rinci.csv` berdimensi c (E5).** Ditulis untuk dua kelas lingkup E5 saja (`sewa ritel`, `sewa perkantoran`), bukan empat kelas lapis umum. Baris E11 per proyek × tipe ditulis untuk 12 pasangan; enam pasangan tanpa unit bernilai 0.
29. **Tanda `AKUN:`.** Debit positif, kredit negatif (sama dengan `tb_awal.csv` dan kunci OPS-40). Akun laba rugi = mutasi kumulatif sejak Januari.
30. **Pemetaan akun laba rugi (tidak disebut kebijakan).** Ditulis: `PENJUALAN` = sewa kotor E5 saja; `POTONGAN` = potongan sewa E5 saja; `K5_PDPT_LAYANAN` = service charge + parkir; `IDLE` = kapasitas menganggur E5; `K15_PDPT_PROPERTI` = pendapatan properti E11 **sebelum** eliminasi internal; `K15_HPP_PROPERTI`, `K15_HPP_GARANSI`, `K15_HPP_OVH_IDLE`, `K15_BEBAN_KAWASAN`, `BEBAN_NRV`, `K15_AMORT_KOMISI`, `K15_BEBAN_PENDANAAN` (akresi), `K15_PDPT_HANGUS` (termasuk akresi batal), `K15_PDPT_IURAN`; `JUAL_KHUSUS` = beban penjualan khusus E5 saja; `PPH_FINAL`; akun beban umum dan pajak seperti OPS-40. (Sejak revisi 11 sebagian daftar berikut sudah ditulis; lihat bagian E.) **Tidak ditulis** karena penampungnya tidak jelas: `HPP` (beban pokok E5 dan eliminasi internal), `BUNGA_BANK` (bruto atau neto bunga dikapitalisasi), `LAIN_LAIN`, amortisasi insentif penyewa, akun menurut sifat (`GAJI_POKOK`, `THR`, `BPJS_*`, `PENY`, `PENY_ROU`, `ENERGI`, `K5_OPS_*`, `K15_OVH_*`), `ELIMINASI`, `SALDO_LABA`. Selisih di baris `AKUN:` laba rugi perlu dibaca lebih dulu sebagai beda penyajian.
31. **Akun neraca.** `UTANG_PPN` = −(awal + PPN keluaran kum − setoran kum) dan `PPN_MASUK` = PPN masukan kum; `UTANG_PPH` = −(awal + beban kini kum − PPh 29 kum) dan `PPH25` = angsuran kum (KONTRAK butir 9). `UM_JUAL` = sewa diterima di muka E5 + uang muka pelanggan lapis umum (nol). `UTANG_PPH_FINAL` = −saldo PPh final. Jumlah akun neraca (tanpa `SALDO_LABA`) diperiksa sama dengan saldo laba akhir setiap bulan.

## C. Pos yang dilewati dan pembagi

- Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati: 41 pos × 3 bulan dan 39 id rinci semuanya dihitung.
- Bagian P sudah tanpa syarat skenario (TAMBAHAN-KUNCI-G). Semua pembagi P-b yang "tidak dijaga" tidak nol pada masukan ini (luas lokasi normal, okupansi normal, jumlah jam orang E5, jumlah nilai jual rencana per proyek, stok awal bahan). Pembagi nol yang dijaga (porsi serah/batal pasangan tanpa unit, biaya per m² pasangan tanpa unit, biaya rata-rata tanah kawasan dan tahap awal) menghasilkan nol.

## D. Tidak teruji oleh masukan ini

1. E11: pemesanan di proyek tanpa serah tidak pernah terhalang PPJB; taksiran biaya penyelesaian (posisi RE negatif) tidak pernah terjadi; tidak ada pembatalan yang melebihi stok; cadangan NRV hanya di tahap awal komersial; kas dibatasi, aset tetap engine, pelepasan engine semuanya nol; bunga dikapitalisasi tidak pernah terpotong oleh batas bunga pinjaman.
2. E5: pro rata kapasitas, minimum ditagih, klaim, pungutan, semua blok konsesi dan konten, upah harian/borongan, harga USD.
3. Lapis umum: valas, skenario L1.17, rugi fiskal awal, derivatif, setoran modal, dividen, pencairan pinjaman, uang muka pelanggan/pemasok, ongkos kirim, revolver menyentuh plafon.
4. `KUNCI.md` dibangkitkan dari hitungan pecahan yang sama dengan `kunci.csv`; ia memperlihatkan aritmetikanya, bukan hitungan kedua yang terpisah. Pemeriksaan silang terpisah hanya identitas (403 butir, semua nol).

## E. Revisi 11

Kunci dan skrip lama disimpan di `/home/claude/skenario_prd72/kunci/lama10/`. Yang diubah hanya `tulis.py` dan `kunci_md.py`; `hitung.py` tidak berubah. K-139, K-132, dan K-70 hanya berubah kalimat; K-139 butir 5 (jumlah pool dikurangi overhead dikapitalisasi) sudah diuji sama dengan hitungan lama di `periksa()`.

1. Akun yang ditambah ke `kunci.csv` (debit positif, kumulatif; Jan / Feb / Mar):
   - `HPP` 144.925.000 / 271.485.000 / 427.615.501
   - `KAPITALISASI_BIAYA` -1.845.370.262 / -3.441.804.534 / -5.380.773.422
   - `KAPITALISASI_BUNGA` -571.165.741 / -1.122.678.338 / -1.740.003.602
   - `BUNGA_BANK` 1.250.000.000 / 2.483.333.333 / 3.700.000.000
   - `K15_OVH_PERIZINAN` 150.600.000 / 301.651.800 / 453.458.859
   - `K15_OVH_KEAMANAN` 251.000.000 / 502.753.000 / 755.764.765
   - `K15_OVH_ASURANSI` 120.480.000 / 241.321.440 / 362.767.087
   - `K15_OVH_PEML_LOKASI` 100.400.000 / 201.101.200 / 302.305.906
   - `SALDO_LABA` -163.728.901.066 / -167.123.184.800 / -173.745.738.337

   Tiga yang pertama baru bernilai menurut kebijakan. `BUNGA_BANK` dan `K15_OVH_*` isinya tetap tetapi baru didefinisikan O.1, jadi baru sekarang bisa ditulis. `SALDO_LABA` disebut di hubungan kontrol O.1 sebagai akun yang sudah memuat laba berjalan; nilainya sama dengan pos `L1.13.SALDO_LABA` dengan tanda terbalik.
2. Kontrol TB, pecahan penuh, ketiga bulan: jumlah akun neraca 0; jumlah akun laba rugi - (minus laba bersih kumulatif + `IDLE` + `K15_HPP_OVH_IDLE`) = 0. Kontrol memakai hitungan lengkap. Komponen yang ikut dihitung tetapi akunnya tidak ditulis: gaji dan komponen SDM, penyusutan aset tetap dan hak guna, energi dan `K5_OPS_*`, `KIRIM` dan `KLAIM` (nol), `LAIN_LAIN`, uang jaminan dipotong, dan amortisasi insentif penyewa. Jumlahnya 5.838.838.347 / 11.726.021.374 / 17.797.149.255.
3. Bukti tidak ada yang ikut berubah: 384 baris lama `kunci.csv` sama satu per satu (123 baris pos laporan dan 261 baris akun); hanya bertambah 27 baris. `kunci_rinci.csv` sama dengan yang lama (780 baris, md5 sama).
4. Beda penyajian lama pada `POTONGAN` dibiarkan: O.1 tidak mengatur akun itu, jadi isinya tetap potongan sewa E5 saja. Amortisasi insentif penyewa mengurangi pendapatan (K-16), tetapi kebijakan tidak menyebut akun TB-nya; di kontrol ia dihitung sebagai komponen tersendiri.
5. `K5_OPS_*`, akun gaji, dan penyusutan hanya disebut sepintas di O.1 tanpa definisi isi, jadi tetap tidak ditulis.
