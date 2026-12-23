# CATATAN PENYUSUN KUNCI: PRD-12 (REKAAN)

Penyusun kunci bekerja dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-12, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv` PRD-12 (dibaca apa adanya, tidak diubah), serta pola PRD-01 (`KEBIJAKAN.md`, `CATATAN-PENYUSUN.md`, `POS-RINCI.csv`, skrip `skenario_prd01/hitung.py`, `tulis.py`, `kunci_md.py`). Skrip kunci: `/home/claude/skenario_prd12/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (dijalankan dengan `python3 -I`). Masukan dibaca langsung dari CSV oleh `hitung.py`, tidak disalin tangan.

## A. Independensi

1. Tidak ada berkas `registry-*.csv`, isi folder `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `kartu/`, `specs56/`, folder `keluaran*`, `hasil.csv`, `banding*.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `CATATAN-PAKET.md`, `uji_*.py`, `bandingkan.py`, atau `banding_rinci.py` yang dibuka, dicari, atau dijalankan. Tidak ada mesin hitung yang dijalankan.
2. Satu hal yang perlu diakui: perintah `ls /home/claude/skenario_prd12/` (untuk memeriksa apakah folder `kunci/` sudah ada) memperlihatkan **nama** berkas `tulis_masukan.py`. Isinya tidak dibuka. Tidak ada tafsiran yang terpengaruh.
3. `DAFTAR-INPUT.csv` dibaca hanya kolom id, tipe, dimensi, masuk_ke, label, catatan (berkas itu tidak punya kolom rumus).

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **`L2.E3.JAM_TERSEDIA` (K-20 lawan K-22a).** Dipakai jam tersedia **shift dasar**; K-22a menyebut jam termasuk shift tambahan hanya pembanding. Terpengaruh: `JAM_TERSEDIA` Maret tahap ekstraksi (bila termasuk shift tambahan, naik satu shift).
2. **`L2.E3.UPAH_VARIABEL` ("Upah harian dan borongan").** K-52 menulis "jumlahnya = (…) ditambah biaya shift tambahan", jadi pos ini **termasuk** biaya shift (Maret: 25.200.000). Terpengaruh: `UPAH_VARIABEL` Maret saja.
3. **`L2.E3.POOL_TUNAI` ("Pool tunai").** Ditafsirkan overhead pabrik tunai pool 4–10, bagian dasar **ditambah** bagian mengikuti kegiatan (K-29a: "jumlah inilah yang dibayar"); pool 1–3 (SDM dan penyusutan) tidak termasuk. Bila mesin memakai bagian dasar saja, selisihnya = jumlah tiga `POOL_*_GERAK`.
4. **K-22a, shift tambahan.** Maret ekstraksi kekurangan 13,85 jam; jam per shift 23 × 8 × 2 × 0,92 = 338,56; ⌈0,041⌉ = 1 shift (cadangan 1). Biaya = 1 × 24.000.000 × indeks upah 1,05. Ikut upah LANGSUNG, dasar utang gaji, alokasi menurut jam orang; tidak ikut BPJS/THR/bonus.
5. **K-21, kg keluar tahap yang tidak dilalui.** Dipakai: kg masuk dan kg keluar bagus minyak kasar di pengeringan = 0 (rantai diteruskan dengan rendemen 1). Hanya memengaruhi `INPUT_STASIUN` (nol) dan memo; tidak ada borongan di pengeringan.
6. **K-21 butir 4, rendemen ekstraksi.** Dipakai kadar × (1 − sisa × porsi ampas ÷ kadar) = kadar − sisa × porsi ampas, juga untuk minyak kasar (porsi ampas 3%, porsi bungkil tidak ikut).
7. **K-23a, NRV.** Memakai harga produk ikutan bulan terbentuk; saldo awal bernilai lama bercampur lewat rata-rata tertimbang (K-23b). Terpengaruh: ampas dan bungkil Maret (`KREDIT_IKUTAN`, `HPP_IKUTAN`, `SALDO_IKUTAN`).
8. **K-28, sel energi langsung.** `L2.E3.ENERGI_UNIT` (listrik di pengeringan dan sortasi) dipakai berdampingan dengan sel yang diisi lapis 3 (air, listrik ekstraksi, bahan bakar). Tidak ada sel yang diisi ganda.
9. **K-34, dasar WIP.** Saldo WIP dihitung dari biaya produksi **sesudah** kredit produk ikutan.
10. **K-15 dan K-66.** Beban olah dan jual produk ikutan masuk dasar PPN masukan dan utang lain-lain, tetapi tidak masuk akrual (K-66 tidak menyebutnya).
11. **K-65†.** `L1.12.SISA_MASA_AWAL` kosong → 12 bulan; saldo pembuka 12 jt diamortisasi 1 jt per bulan; pembayaran Januari 24 jt diamortisasi 2 jt per bulan mulai Januari.
12. **K-64, sewa.** Nilai kini dihitung dari pembayaran bulan mulai (20 jt) sebagai anuitas di muka 24 bulan, 1% per bulan; pembayaran per bulan diambil dari isian (20 jt Februari dan Maret).
13. **K-63, pelepasan.** Kendaraan dihapus Maret dengan akumulasi per akhir Februari (200 jt + 2 × 4.166.666,67); tanpa penyusutan Maret; rugi 11.666.666,67.
14. **K-82†/K-84†/K-96†.** Saldo PPN dan utang PPh masuk liabilitas modal kerja **bertanda**. Pada masukan ini keduanya selalu positif, jadi cabang negatif tidak teruji.
15. **Baris `AKUN:`.** Pola PRD-01: neraca = saldo akhir; laba rugi = kumulatif sejak Januari; debit positif. `UTANG_PPN` = saldo awal + PPN keluaran kumulatif − setoran kumulatif, `PPN_MASUK` = PPN masukan kumulatif; `UTANG_PPH` = beban pajak kini kumulatif, `PPH25` = angsuran kumulatif. `HPP` = beban pokok produk utama saja (menganggur, susut opname `AFKIR`, dan `HPP_IKUTAN` terpisah). Ditambahkan dibanding PRD-01 (akun yang penyajiannya tidak bergantung pada kapitalisasi ke persediaan): `KIRIM`, `KOMISI`, `PROMOSI`, `LISTING`, `CKPN_BEBAN`, `BUNGA_BANK` (berjangka + revolver), `BUNGA_SEWA`, `PDPT_BUNGA`, `LABA_JUAL_ASET`, `LAIN_LAIN` (hanya input lain-lain, tanpa laba pelepasan), `PAJAK_KINI`, `IMBALAN`, `AMORT_PREPAID`, `GA_SEWA_KANTOR`, `GA_PROFESIONAL`, `GA_ATK`. Akun beban menurut sifat yang sebagian dikapitalisasi (gaji, penyusutan, energi, overhead) sengaja tidak dikunci. Selisih pada baris `AKUN:` laba rugi perlu dibaca sebagai beda penyajian lebih dulu.
16. **K-02, saldo pembuka.** `saldo_awal.csv` dan `tb_awal.csv` dipakai apa adanya; neraca pembuka seimbang (selisih 0) dan saldo laba 2.020.820.000 tidak diturunkan ulang.
17. **Pasangan produk × kanal tanpa volume** (mis. pati × ekspor) tidak menghasilkan pendapatan; `PDPT_NETO` ditulis 0 untuk pasangan itu.

## C. Pos yang dilewati

Tidak ada. Semua 41 pos `POS-LAPORAN.csv` × 3 bulan dan semua 38 id `POS-RINCI.csv` per anggota per bulan terhitung dari kebijakan. Pos yang nol karena blok netral (PPh final, OCI lindung nilai, pajak tangguhan, OCI pengukuran kembali) ditulis 0 sesuai K-17, K-85, K-86, K-57.

## D. Syarat P

Menurut `TAMBAHAN-KUNCI-G.md`, butir "hasilkan masukan" dan "syarat skenario" kartu tidak berlaku; KEBIJAKAN PRD-12 bagian P tidak memuat syarat bernomor. Pembagi yang wajib tidak nol (bagian P(b)) memang tidak nol pada masukan ini: kadar diisi keempat produk, isi per sak diisi, rafaksi 4%, jumlah jam orang, jumlah basis pool, jam tersedia, stok awal + pembelian/produksi/terbentuk semuanya positif.

## E. Belum selesai atau tidak teruji oleh masukan ini

1. Batas shift cadangan tidak mengikat (butuh 1, cadangan 1); pengeringan tidak pernah membuka shift; shift hanya Maret.
2. Faktor serap < 1 hanya Januari (0,8273); Februari dan Maret 1.
3. Rekening koran dilunasi habis di Januari dan tidak ditarik lagi; plafon tidak teruji.
4. PPN lebih bayar dan PPh lebih bayar tidak terjadi (cabang bertanda negatif tidak teruji).
5. Netral/kosong: skenario L1.17, valas, provisi, OCI, pajak tangguhan, uang muka, biaya bersama entitas, rugi fiskal, PPh 29, selisih tarif borongan produk, proses ulang, kanal internal, blok K-17.
6. Tidak ada bulan AKTUAL; varians dan pembanding aktual tidak teruji. Pos memo bagian O tidak dikunci.
7. `KUNCI.md` dibangkitkan dari hitungan pecahan yang sama dengan `kunci.csv`; pemeriksaan yang terpisah hanya identitas di bagian akhirnya (188 butir, semua nol).

## Revisi 11

1. **Yang berubah di kebijakan.** K-34 dan K-17 berganti kalimat saja; bagian O menambah akun BIAYA_DISERAP. Cara menghitung biaya produksi tetap, dan masukan tidak berubah.
2. **Akun yang ditambah: `AKUN:BIAYA_DISERAP`** (pengurang beban, kredit, kumulatif, tanpa saldo pembuka), Januari / Februari / Maret: -413.614.234 / -900.690.237 / -1.449.693.004. Arus sebulan = minus (upah langsung ke produk + energi proses + alokasi sepuluh pool + bagian mengikuti kegiatan) semua produk; rinciannya di bagian terakhir `KUNCI.md`. K3_HAK_BAHAN dan K3_BEBAN_HAK_BAHAN nol, tidak ditulis.
3. **Kontrol TB (pecahan penuh, semua selisih nol tiap bulan).** (1) Jumlah akun neraca termasuk saldo laba = 0. (2) Jumlah akun laba rugi selain IDLE = minus laba bersih kumulatif: -267.278.510 / -426.971.435 / -856.623.632 (dari laba bulanan yang sudah dibulatkan; bisa beda satu rupiah dari pembulatan jumlahnya). (3) HPP + AFKIR + HPP_IKUTAN = pemakaian bahan + biaya konversi − kenaikan barang dalam proses, barang jadi, dan produk ikutan. (4) Arus BIAYA_DISERAP = biaya SDM LANGSUNG + energi + sepuluh pool − beban menganggur. Akun laba rugi yang tetap **tidak ditulis** di kunci (seperti semula), tetapi dihitung di dalam `tulis.py` untuk kontrol butir 2: ENERGI, tujuh akun OVH_, GAJI_POKOK, UPAH_HARIAN, THR, BONUS, lima akun BPJS_, PENY, PENY_ROU, JUAL_KHUSUS (dan PAJAK_TANGGUHAN, JASA_MANAJEMEN, PROVISI_BEBAN yang nol).
4. **Bukti yang lain tidak berubah.** Semua 279 baris `kunci.csv` lama (pos laporan dan akun) sama persis dengan yang baru; tambahannya hanya tiga baris BIAYA_DISERAP. `kunci_rinci.csv` sama byte demi byte. Salinan lama: `/home/claude/skenario_prd12/lama10/`.
5. **Skrip.** `hitung.py` (DISERAP dan dua kontrol per bulan di `periksa()`), `tulis.py` (akun baru dan kontrol TB), `kunci_md.py` (bagian baru). `masukan/` tidak disentuh.
6. **Tafsiran.** Tidak ada tafsiran baru yang berisiko: isi akun didefinisikan lengkap dan cocok dari dua arah. Saldo laba tetap tidak ditulis sebagai baris akun, tetapi ikut dijumlah di kontrol neraca.
7. **Berkas terlarang.** Tidak ada yang dibuka. Nama berkas di folder paket dan `skenario_prd12/` (termasuk `tulis_masukan.py`) terlihat lewat daftar isi folder; isinya tidak dibaca.
