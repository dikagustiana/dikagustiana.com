# CATATAN PENYUSUN: skenario dan kunci OPS-31 (REKAAN)

Penyusun bekerja dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-31, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan contoh PRD-01 (masukan, kebijakan, kunci, catatan penyusun, skrip hitung tangan). Skrip: `/home/claude/skenario_ops31/hitung.py`, `tulis.py`, `kunci_md.py`.

## A. Pengakuan soal independensi

1. Tidak ada berkas terlarang yang dibuka, dibaca, dicari isinya, atau dijalankan: tidak `registry-*.csv`, tidak folder `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/` (termasuk BP-SKEMA.md), `kartu/`, `specs56/`, `keluaran*`, tidak `banding*.csv`, `hasil.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `uji_*.py`, `bandingkan.py`, `banding_rinci.py`. Tidak ada mesin hitung yang dijalankan selain tiga skrip saya.
2. Satu hal yang perlu diketahui: satu kali saya menjalankan `ls` pada folder `PRD-01/` (bukan pada folder terlarang) untuk melihat nama berkas contoh. Daftar nama itu ikut memperlihatkan bahwa di sana ada `paket`, `keluaran`, `MUTASI.csv`, `SELISIH.md`, `banding.csv`, dan `banding_rinci.csv`. Hanya namanya yang terlihat; isinya tidak dibuka.
3. BP-SKEMA §1–§3 tidak saya baca karena berada di `kerja/` yang dilarang seluruhnya. Semua tafsiran di bawah berasal dari KEBIJAKAN saja.

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **Tanda baris `AKUN:` di `kunci.csv`.** Tugas menyebut "saldo normal positif", sedangkan KONTRAK butir 4 dan kunci PRD-01 yang sudah teruji memakai debit positif dan kredit negatif. Dipakai: **debit positif, kredit negatif** (sama dengan `tb_awal.csv` dan PRD-01). Akun pengurang pendapatan (`POTONGAN`, `PROMO_RAFAKSI`, `RETUR`) positif di kedua tafsiran. Yang berbeda bila mesin memakai "saldo normal positif": semua akun liabilitas, ekuitas, `CKPN`, `AKUM`, `PENYISIHAN_PERS`, `PENJ_DAGANG`, `PENGURANG_PRINSIPAL`, `PDPT_BUNGA`, `LABA_JUAL_ASET`, `LAIN_LAIN` akan berselisih tepat dua kali nilainya (beda tanda saja).
2. **Akun mana menampung apa.** Kebijakan tidak menyebutnya. Baris `AKUN:` laba rugi saya isi **menurut sifat**, kumulatif sejak Januari: `PENJ_DAGANG` = pendapatan kotor; `HPP` = beban pokok barang terjual saja (K-28); `AFKIR` = penghapusan persediaan; `RUSAK_RETUR`, `SUSUT_SELISIH`, `BEBAN_NRV`, `BEBAN_KLAIM_TOLAK`; `PENGURANG_PRINSIPAL` = insentif + klaim barang rusak (kredit); `GDG_*` = pool 4–10 (bagian dasar + bertarif); `GAJI_POKOK`, `UPAH_HARIAN`, `THR`, `BONUS`, `BPJS_*` = semua kelompok; `PENY` = semua aset tetap, `PENY_ROU` = aset hak guna; `KIRIM_BBM`, `KIRIM_PERAWATAN`, `KIRIM_TOL`, `KIRIM_JASA`, `BIAYA_SALURAN`, `JUAL_KHUSUS`; `BEBAN_BUNGA_STOK`; `BUNGA_BANK` = kredit investasi + rekening koran. Dengan susunan ini, jumlah semua baris `AKUN:` (tanpa `IDLE`) + saldo laba pembuka − dividen kumulatif = nol tiap bulan (diuji di `tulis.py`). Selisih di baris-baris ini perlu dibaca sebagai beda penyajian lebih dulu.
3. **`AKUN:IDLE`.** Diisi beban kapasitas menganggur kumulatif (11.751.234 di Maret). Ia reklasifikasi dari biaya yang sudah ada di akun menurut sifat, jadi kalau `IDLE` dan akun sifat sama-sama dihitung penuh, neraca saldo berlebih sebesar itu. Salah satu dari keduanya pasti beda penyajian dengan mesin; saya tidak tahu yang mana.
4. **`AKUN:SALDO_LABA` tidak ditulis** (mengikuti PRD-01), karena tidak jelas apakah akun itu memuat laba berjalan. Pos `L1.13.SALDO_LABA` tetap ada.
5. **Akun PPN dan PPh.** Mengikuti pola PRD-01: `UTANG_PPN` = saldo awal + PPN keluaran kumulatif − setoran kumulatif (kredit); `PPN_MASUK` = PPN masukan kumulatif (debit); `UTANG_PPH` = beban pajak kini kumulatif (kredit); `PPH25` = angsuran kumulatif (debit).
6. **K-29 dan K-30, pool SDM tidak langsung.** Tabel menyebut sifat SEMI tetapi tidak menyebut porsi variabelnya. Skenario mengisi `POOL_VAR_PCT` 20% untuk pool itu, 60% listrik, 50% air, 40% pemeliharaan alat. Terpengaruh: `IDLE`, `OVH_PRODUK` Maret.
7. **K-31, cakupan beban menganggur.** "Bagian tetap semua pool" ditafsirkan mencakup kesepuluh pool, termasuk SDM tidak langsung, staf gudang dan toko, dan penyusutan. Terpengaruh: `IDLE`, `L1.15.HPP` Maret.
8. **K-29a dan K-07, indeks tarif pool.** Bagian bertarif = tarif × jam alat semua produk × indeks inflasi bulan itu. Ikut dasar akrual, dasar PPN masukan, dan utang lain-lain.
9. **K-22, jam orang tersedia.** Tanpa faktor henti, sesuai kalimat kebijakan; jam alat tersedia memakai faktor henti. Aktivitas `retur` tidak punya jam alat (rasio jam alat nol).
10. **K-21, bobot retur di aktivitas simpan.** Skenario mengisi bobot retur 0,5 di `simpan` dan 1 di `retur`. Dasar bobot retur adalah seluruh unit retur (layak dan rusak), sesuai K-21. Bobot keluar `muat dan kirim` 0,9.
11. **K-13, unit retur.** Unit retur = volume jual × persen retur per kanal, dijumlahkan per produk; nilai retur memakai dasar setelah potongan dan promo. Retur diisi juga di kanal toko untuk atasan (1%), lewat `L3.OPS31.RETUR_ONLINE_PCT` yang berdimensi produk × kanal. Bila baris lapis 3 itu hanya diteruskan untuk kanal online, sel toko akan hilang.
12. **K-11, margin department store.** `L3.OPS31.MARGIN_DS_PCT` berdimensi kanal; diisi hanya di `konsinyasi`. Potongan gabungan = markdown + margin (30% untuk kedua produk di konsinyasi). Pos rinci `L2.E1.DISKON` = potongan gabungan itu; promo dan rafaksi tidak punya pos rinci sendiri.
13. **K-10, alokasi tepat.** Diisi di semua enam sel, termasuk yang bernilai 1, karena kosong berarti nol.
14. **K-25, target stok dan hari.** Hari waktu tunggu, siklus, dan pengaman memakai isian bulan itu; stok tambahan atasan turun dari 3 ke 2 hari di Maret. Maret memakai unit terjual Maret sendiri (K-03) dibagi 31.
15. **K-27, kompensasi penurunan harga.** Dasarnya stok unit akhir bulan lalu; diisi atasan Februari (Rp 1.000) dan bawahan Maret (Rp 1.500).
16. **K-28c, piutang prinsipal.** Saldo dihitung ulang tiap bulan dari klaim bersih bulan itu × hari ÷ hari kalender; vendor utama 30 hari, sehingga di Februari saldonya melebihi klaim sebulan (30 ÷ 28). Saldo pembuka adalah angka rekaan, tidak diturunkan dari rumus. Kas yang diterima dari prinsipal = klaim bersih − kenaikan piutang.
17. **K-28c, uang muka vendor.** Bulan berjalan diisi lewat `L3.OPS31.UANG_MUKA_VENDOR`; saldo pembuka lewat `L2.E1.UM_PRINSIPAL` di `saldo_awal.csv`.
18. **K-28a, saldo pembuka penyisihan.** Angka rekaan bulat (12 juta dan 13 juta), dekat dengan hasil rumus atas saldo pembuka tetapi tidak sama. Beban penurunan nilai Januari memuat selisih itu.
19. **K-28d, bunga pembiayaan.** Dihitung dari saldo pembiayaan akhir bulan lalu (Januari: saldo pembuka 480 juta), tidak masuk dasar PPN.
20. **K-15a, kanal online.** Porsi armada sendiri, km, liter, perawatan, dan biaya trip dikosongkan; tiga pembagi tetap diisi. Trip online nol; seluruhnya jasa angkut.
21. **K-18, SPG.** 5 counter × 1,5 = 7,5 orang, tidak dibulatkan; ikut THR, bonus, BPJS, dan utang gaji kelompok JUAL. Saldo pembuka utang THR JUAL memakai 13,5 orang.
22. **K-52 dan K-56.** Upah harian dan borongan masuk dasar utang gaji kelompok LANGSUNG, tidak menambah dasar BPJS, THR, atau bonus. Pos rinci `L2.E1.UPAH_VARIABEL` = jumlah harian + borongan sesudah indeks upah.
23. **K-66.** Dasar akrual = 5 pos beban umum tunai + pool 4–10. Promosi, listing, dan beban penjualan engine tidak masuk.
24. **K-64, tujuan sewa.** Sewa ruang pamer bertujuan JUAL, sehingga penyusutan hak guna masuk beban penjualan, bukan pool penyusutan.
25. **K-103, pengukuran kembali imbalan kerja.** Kalimat "+ penyesuaian" tidak menyebut tanda. Dipakai: arus kas operasi dikurangi kerugian pengukuran kembali (Rp 6 juta di Maret), karena kenaikan liabilitas imbalan kerja itu nonkas. Terbukti lewat uji kas metode langsung.
26. **K-85.** Saldo pajak tangguhan diisi per akhir bulan (10 / 12 / 9 juta, pembuka 10 juta); tidak dikaitkan dengan OCI.
27. **K-65.** Saldo pembuka biaya dibayar di muka diamortisasi 1/12 per bulan; `L1.12.SISA_MASA_AWAL` kosong.
28. **Saldo pembuka aset tetap dan basis upah** ditulis dua kali seperti PRD-01: aset di `isian.csv` (`L1.11.HARGA_AWAL`, `L1.11.AKUM_AWAL`) dan `saldo_awal.csv` (`L1.11.HARGA`, `L1.11.AKUM`); basis upah di atribut `anggota.csv` dan baris `L2.E1.BASIS_UPAH`.
29. **Di luar syarat bagian P, sengaja ditambahkan** supaya kebijakan lapis umum yang belum pernah diuji ikut terkena: provisi (K-67), pengukuran kembali dan OCI (K-57), pajak tangguhan (K-85), uang muka pelanggan dan pemasok (K-93). Bila pos ini menimbulkan selisih, sumbernya mudah dipisahkan.

## C. Syarat skenario bagian P

Kelima belas syarat terpenuhi; bukti angka ada di `KUNCI.md` bagian 8. Tidak ada syarat yang gagal. Semua pembagi wajib tidak nol; setiap produk terjual dan dibeli tiap bulan; setiap kanal punya penjualan tiap bulan.

## D. Belum selesai atau tidak teruji oleh skenario ini

1. Plafon rekening koran tidak pernah mengikat (penarikan terbesar 15 juta dari plafon 500 juta). Tiga cabang lain teruji: tarik (Januari), lunasi sebagian (Februari), lunasi sampai habis (Maret).
2. Aktivitas penentu selalu `ambil dan kemas`. Yang berganti hanya acuan: ruang simpan di Januari dan Maret, aktivitas di Februari.
3. Kebutuhan beli tidak pernah menyentuh batas nol.
4. Saldo PPN selalu kurang bayar dan utang PPh selalu positif; cabang lebih bayar tidak teruji.
5. Tidak teruji: valas, input skenario L1.17, biaya bersama entitas, rugi fiskal awal, PPh 29, derivatif, kas dibatasi, dana talangan, blok K-17, bonus dibayar (bulan 12).
6. Hanya tiga bulan BP; varians dan pembanding aktual tidak teruji. Pos analisis bagian O tidak masuk kunci.
7. `KUNCI.md` dibangkitkan skrip dari hitungan pecahan yang sama dengan `kunci.csv`; ia memperlihatkan aritmetikanya tetapi bukan hitungan kedua. Pemeriksaan yang benar-benar terpisah: identitas di `KUNCI.md` bagian 7, kas metode langsung, dan neraca saldo dari baris `AKUN:`.
