# CATATAN PENYUSUN KUNCI: PRD-10 (REKAAN)

Kunci dihitung tangan dari `KEBIJAKAN.md` PRD-10 dan `masukan/` yang sudah ditetapkan; `masukan/` tidak diubah. Bahan yang dibaca: `KONTRAK.md`, `KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv`, serta pola PRD-01 (`KEBIJAKAN.md`, `kunci.csv`, `kunci_rinci.csv`, `CATATAN-PENYUSUN.md`, sebagian `KUNCI.md`, dan `skenario_prd01/hitung.py`, `tulis.py`, `kunci_md.py`). Skrip: `/home/claude/skenario_prd10/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (dijalankan dengan `python3 -I`).

## A. Pengakuan soal independensi

1. Tidak ada berkas `registry-*.csv`, folder `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `kartu/`, `specs56/`, folder `keluaran*`, `hasil.csv`, `banding*.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `CATATAN-PAKET.md`, `uji_*.py`, `bandingkan.py`, atau `banding_rinci.py` yang dibuka, dicari, atau dijalankan. Tidak ada isi `/tmp` dan tidak ada berkas `.xlsx` yang dibuka. Tidak ada mesin hitung lain yang dijalankan.
2. Folder `skenario_prd10/` tidak di-`ls`; hanya subfolder `kunci/` milik saya yang dibuat dan dilihat.
3. `TAMBAHAN-KUNCI-G.md` dibaca baris 1–21 saja. Untuk mencari batasnya, satu perintah `grep -n` mencetak baris judul "Pelajaran gelombang 1 (untuk PENULIS KEBIJAKAN gelombang berikutnya)" (hanya judul itu, tanpa isi bagiannya).

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **O.2, akun TB laba rugi di `kunci.csv`.** Baris `AKUN:` laba rugi diisi kumulatif sejak Januari, debit positif, menurut tabel O.2: `PENJUALAN` = kotor kedua engine termasuk kanal pabrik sendiri; `HPP` = beban pokok produk pabrik (K-35) + beban pokok hasil kebun terjual (K-136b) saja; `IDLE`, `AFKIR`, `HPP_IKUTAN`, `BEBAN_DEPLESI`, `SUSUT_PERS` terpisah; `ENERGI`, `OVH_*` (pool 4–10 pabrik, pool 4 sampai 6 termasuk bagian mengikuti kegiatan) dan `OVH_T_*` (pool 4–9 kebun, pool 4 dan 6 termasuk bagian mengikuti kegiatan) menurut sifat; `GAJI_POKOK` = gaji termasuk lembur kelima kelompok; `UPAH_HARIAN` = upah harian pabrik + upah harian dan borongan kebun; `LABA_JUAL_ASET` bertanda kredit (rugi Maret muncul positif). Akun yang nol di seluruh horizon (VARIANS, UNTUNG_NW, PPH_FINAL, beban umum tunai yang tidak diisi, dan seterusnya) tidak ditulis. Terpengaruh: semua baris `AKUN:` laba rugi.
2. **Akun PPN dan PPh.** Pola PRD-01 dipakai: `UTANG_PPN` = saldo awal + PPN keluaran kumulatif − setoran kumulatif (kredit); `PPN_MASUK` = PPN masukan kumulatif (debit); `UTANG_PPH` = saldo awal (nol) + beban pajak kini kumulatif; `PPH25` = angsuran kumulatif. `SALDO_LABA` tidak ditulis sebagai baris AKUN (seperti PRD-01), karena saldo TB-nya bergantung pada cara mesin menutup laba rugi.
3. **K-142 butir 4, kuantitas transfer.** Penjualan internal diambil dari sisi kebun (pendapatan neto kanal pabrik sendiri), pembelian pabrik dari rencana pabrik sendiri. Pada masukan ini keduanya cocok sampai orde 1e-22 kg (porsi kanal 34 digit), jadi selisihnya di pembelian bersih praktis nol (orde 1e-18 rupiah).
4. **K-123a butir 5–6, hamparan tebu.** Hasil rata-rata per populasi-hari hamparan tebu memakai kg tebang keprasan dibagi hektare-hari kedua petak tebu (termasuk tanaman pertama), sehingga premi tebang Rp5/kg menjadi ±Rp4.000 per hektare-hari dan dikalikan hektare-hari kedua petak. Ini bacaan harfiah kebijakan. Terpengaruh: `L3.PRD10.TARIF_UPAH_POPULASI`, `L2.E4.UPAH_VARIABEL`, biaya SDM LANGSUNG, semua pos turunannya.
5. **K-121, bobot tanaman pertama.** Bulan tanam (Januari) bobot = 150 × 31 × 0,5; Februari dan Maret menambah pertambahan × hari penuh dari bobot akhir bulan lalu. Petak ini belum ditebang, jadi bobot hanya muncul di pos rinci.
6. **K-135 butir 5–6.** Sisa hari produksi memakai umur akhir bulan K-121; untuk kohort berporsi menghasilkan nol, porsi amortisasi nol walau umur melewati umur ekonomis (keprasan 331 hari lawan 365).
7. **K-65, biaya dibayar di muka.** Saldo pembuka 120 jt ÷ masa manfaat 12 = 10 jt per bulan (sisa masa awal kosong), ditambah pembayaran Januari 240 jt ÷ 12 = 20 jt per bulan mulai Januari.
8. **K-64, sewa.** Nilai kini dihitung ulang tiap bulan dari pembayaran bulan itu (90 jt, tetap), anuitas di muka 24 bulan, 1% per bulan; penyusutan hak guna = nilai kini ÷ 24 mulai Februari, bertujuan PABRIK sehingga dibagi 62/38 ke pool 3 kedua engine.
9. **K-63, pelepasan truk.** Akumulasi per akhir Februari (720 jt + 2 × 16,875 jt); tanpa penyusutan Maret. Rugi 96,25 jt.
10. **K-90, piutang kanal kebun.** `pembeli luar` = neto × (1 + 1 × 11%) × 7 ÷ hari kalender; kanal pabrik sendiri nol. Cadangan pembuka 1,5 jt pembeli luar ikut dasar beban kerugian piutang Januari.
11. **K-66, akrual.** Dasar = beban umum tunai + overhead tunai kedua engine (pool 4–10 pabrik dengan bagian mengikuti kegiatan + energi proses; pool 4–9 kebun dengan bagian mengikuti kegiatan). Tidak memuat beban olah dan jual produk ikutan, pembelian, bibit, upah.
12. **L1.13.MODAL dan L1.13.OCI.** Modal tetap 60 miliar (tanpa setoran); OCI dan akumulasinya nol.
13. **Pos rinci berdimensi kanal.** `L2.E3.PDPT_NETO` ditulis untuk 3 produk × 2 kanal pabrik (pasangan tanpa volume bernilai nol); `L2.E4.PDPT_NETO` untuk 3 produk × 2 kanal kebun.
14. **L2.E4.BOBOT dan L2.E4.UMUR** ditulis per kohort apa adanya (umur blok karet belum menghasilkan turun ke 134 hari di Februari karena sisip, K-121).

## C. Syarat P

Tambahan mandor: bagian P tidak memuat syarat skenario, dan masukan tidak dibuat penyusun kunci. Klaim yang disebut kebijakan dicocokkan dengan hitungan dan semuanya terpenuhi: tahap penentu penggilingan tebu (Januari, Maret) dan pengeringan kakao (Februari); faktor serap pabrik di bawah 1 hanya Februari (0,8996); jam kurang hanya Februari di hamparan karet (310,06 jam) dan hamparan kakao (686,56 jam); utilisasi kebun 97,3% / 97,8% / 98,2% di atas 85%, jadi beban menganggur kebun nol; tidak ada pembagi dijaga yang nol pada pos laporan atau rinci.

## D. Belum selesai atau tidak teruji

1. Tidak ada pos yang dilewati: semua 41 pos POS-LAPORAN × 3 bulan dan 39 pos POS-RINCI terhitung.
2. Tidak teruji oleh masukan ini: skenario L1.17, valas, shift tambahan pabrik, nilai wajar aset biologis, plasma, afkir, klaim dan retur kebun, provisi, pengukuran kembali imbalan kerja, pajak tangguhan, uang muka, rugi fiskal, PPh 29, rekening koran menyentuh plafon atau ditarik (hanya dilunasi Januari), pool berbasis nol.
3. `KUNCI.md` dibangkitkan dari hitungan pecahan yang sama dengan `kunci.csv`; pemeriksaan yang benar-benar terpisah adalah identitas di bagian 4 `KUNCI.md` (neraca, kas metode langsung, mutasi, alokasi habis) dan kecocokan kuantitas transfer kebun lawan pembelian pabrik, yang dihitung dari dua jalur berbeda.

## Revisi 11 (jenis `tb`: hanya akun TB)

1. **K-nn yang diubah di hitungan:** tidak ada. Komponen K-28, K-32, K-33, K-132, dan K-133 diambil dari hitungan lama. Yang ditambah hanya akun O.2 `BIAYA_DISERAP`.
2. **Akun baru `AKUN:BIAYA_DISERAP`** (kredit, kumulatif) Januari / Februari / Maret = -6.479.075.340 / -12.811.896.267 / -19.448.220.702. Isi: pabrik (upah langsung + energi proses + overhead per produk, sebelum kredit produk ikutan) + kebun, semua kohort (upah langsung + overhead, dikapitalisasi maupun tidak). Rincian per komponen ada di `KUNCI.md` bagian 5. Jumlah yang sama didapat lewat jalan kedua: seluruh biaya SDM LANGSUNG + energi + semua pool kedua engine − beban kapasitas menganggur kedua engine (sama tepat dalam pecahan).
3. **Akun bernilai nol yang tidak ditulis:** `K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN`. Kebijakan menyatakan keduanya nol; tidak ditambahkan sebagai baris nol. Tidak ada akun yang keluar.
4. **Kontrol TB** (di `tulis.py`, presisi penuh, atas semua akun yang ditulis): jumlah akun neraca + saldo laba (termasuk laba berjalan) + OCI = 0 tiap bulan; jumlah akun laba rugi = −laba bersih kumulatif + saldo IDLE tiap bulan, sisa 0. Saldo IDLE Januari / Februari / Maret = 0 / 67.059.168 / 67.059.168. `SALDO_LABA` dan OCI tetap tidak ditulis sebagai baris `AKUN:`, seperti semula.
5. **Bukti tidak ada yang lain berubah:** 369 baris lama `kunci.csv` (123 baris pos laporan dan 246 baris akun) sama semua dengan salinan lama; hanya 3 baris bertambah. `kunci_rinci.csv` (489 baris) sama byte demi byte. Salinan lama: `/home/claude/skenario_prd10/kunci/lama10/`.
6. **Tafsiran baru yang berisiko:** tidak ada; O.2 menyebut komponennya satu per satu. Pernyataan lama di catatan ini bahwa akun menurut sifat ditulis tanpa akun lawan kapitalisasi tidak berlaku lagi: lawannya sekarang `BIAYA_DISERAP`, dan sisa selisih hanya IDLE.
7. **Berkas terlarang:** isi registry, `paket/`, `tertutup/`, mesin, keluaran mesin, dan skrip pembuat masukan tidak dibuka. Nama folder dan berkas terlarang sempat tampak di daftar isi folder.
