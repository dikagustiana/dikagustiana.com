# CATATAN PENYUSUN: skenario dan kunci OPS-41 (REKAAN)

Penyusun bekerja dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-41, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan contoh OPS-31 (masukan, kebijakan, kunci, catatan penyusun, tiga skrip hitung tangan) serta tiga berkas masukan OPS-40 sebagai pola format. Skrip: `/home/claude/skenario_ops41/hitung.py`, `tulis.py`, `kunci_md.py`.

## A. Pengakuan soal independensi

1. Tidak ada berkas terlarang yang dibuka, dibaca, dicari isinya, atau dijalankan: tidak `registry-*.csv`, tidak folder `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/` (termasuk BP-SKEMA.md), `kartu/`, `specs56/`, `keluaran*`, tidak `banding*.csv`, `hasil.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `uji_*.py`, `bandingkan.py`, `banding_rinci.py`. Tidak ada mesin hitung yang dijalankan selain tiga skrip saya. Tidak ada `ls` pada folder `backtest/` mana pun; `ls` hanya dijalankan pada `skenario_ops40/` dan `skenario_ops41/`.
2. BP-SKEMA §1–§3 tidak dibaca karena berada di `kerja/` yang dilarang seluruhnya. `PRD-03/masukan/anggota.csv` (disebut bagian P sebagai pola dimensi lapis umum) juga tidak dibaca karena tidak ada di daftar yang boleh; polanya diambil dari `OPS-31/masukan/anggota.csv`.
3. Lapis umum disalin dari `skenario_ops31/hitung.py` lalu setiap K-nn bagian F–N dibandingkan kalimat per kalimat dengan OPS-31 (lewat `diff` dua berkas kebijakan yang boleh dibaca). Bagian B–E ditulis baru.

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **Tanda baris `AKUN:`.** Debit positif, kredit negatif, sama dengan `tb_awal.csv` dan kunci OPS-31. Akun laba rugi kumulatif sejak Januari; akun neraca saldo akhir.
2. **Akun mana menampung apa (kebijakan tidak menyebut).** Diisi menurut sifat: `ARM_PDPT_DASAR`, `ARM_PDPT_TAMBAHAN`, `ARM_PDPT_LEWAT` (kredit), `POTONGAN`, `KLAIM` (debit), `ARM_PDPT_KLAIM` = klaim yang pulih; `ARM_BBM`, `ARM_BAHAN_AWAT`, `ARM_SERVIS`, `ARM_DARURAT`, `ARM_UJ`, `ARM_RUTE`, `ARM_TANGANI`, `ARM_SEWA_VENDOR`, `ARM_AMORT_DOCKING`, `ARM_PENY_UNIT`; `OVH_ARM_*` = pool 4–9 (bagian dasar + bertarif); `GAJI_POKOK`, `UPAH_HARIAN`, `THR`, `BONUS`, `BPJS_*` semua kelompok; `PENY` = semua aset register (termasuk armada lama PABRIK), `PENY_ROU`; `KIRIM`, `KOMISI`, `PROMOSI`, `LISTING`, `JUAL_KHUSUS`, `CKPN_BEBAN`; `GA_*`, `IMBALAN`, `AMORT_PREPAID`. Jumlah semua baris `AKUN:` (tanpa `IDLE`) + saldo laba pembuka − dividen kumulatif = nol tiap bulan. Selisih di baris ini dibaca sebagai beda penyajian lebih dulu.
3. **Tiga tebakan akun yang paling lemah.** (a) `LABA_JUAL_ASET` memuat laba pelepasan register **dan** rugi pelepasan unit kelolaan engine (tidak ada akun khusus di AKUN-TB); (b) `JASA_MANAJEMEN` memuat alokasi biaya bersama (K-45); (c) `IDLE` diisi beban menganggur kumulatif walau ia reklasifikasi dari akun sifat (pola OPS-31). `AKUN:HPP`, `VARIANS`, `ARM_INPUT_LAIN`, `SALDO_LABA` tidak ditulis: `HPP` karena tidak jelas apa isinya di engine ini.
4. **`L3.OPS41.PELEPASAN_UNIT`** ("Unit dilepas per bulan") ditafsirkan sebagai **unit keluar armada K-10** (unit tersedia ÷ umur sampai dilepas), bukan unit kelolaan dilepas K-28b. Bila mesin memaksudkan K-28b, selisihnya penuh (2,4 lawan 0 di Januari).
5. **`L3.OPS41.VOL_HARI_SEWA` dan `HARGA_HARI`.** Hari sewa K-12 butir 4 (sebelum skenario, sama dengan volume) dan tarif per hari sebelum skenario. Tiga sel tanpa porsi unit dan tanpa tarif ditulis nol (12 sel × 3 bulan ditulis semua).
6. **K-12, durasi pecahan.** Durasi sewa harian 0,25 bulan dan sewa dengan sopir 0,5 bulan; porsi hari tersewa = 1 − 2 ÷ (0,25 × hari kalender) dst. Kebijakan tidak melarang durasi di bawah satu bulan. Terpengaruh: semua volume dua jenis sewa itu.
7. **K-13, sel bertarif bulanan.** Tarif harian benar-benar tidak ditulis di `isian.csv` (bukan nol) untuk 4 sel bertarif bulanan. Tarif bulanan dibagi hari kalender, jadi pendapatan per unit tersewa sebulan sedikit di bawah tarif bulanan karena porsi hari tersewa.
8. **K-20, sewa harian.** Porsi km ditanggung nol, sehingga km sewa harian tidak masuk km total dan tidak menimbulkan BBM, ban, pelumas, maupun servis per km, walau `KM_PER_HARI` diisi. Itu bunyi K-20 dan K-26; secara bisnis servis per km jadi kurang.
9. **K-21 dan K-22.** Target stok memakai pemakaian **rencana** bulan berikut (sesudah selisih pemakaian), dibagi hari kalender bulan itu. Selisih pemakaian ban kosong. Harga tidak diindeks.
10. **K-24.** Kasbon dihitung dari beban uang jalan dan tol **sesudah** indeks inflasi. Penumpang rata-rata diisi di semua sel bervolume; hanya tiga sel yang punya biaya penanganan.
11. **K-27.** Klaim yang pulih masuk lain-lain dan `ARM_PDPT_KLAIM`; beban pokok memuat kerusakan bruto. Kas diterima = klaim − kenaikan piutang klaim.
12. **K-28, sisa umur pecahan.** Saldo awal perawatan besar minibus 36 juta dengan sisa umur **2,5** bulan: 14,4 juta di Januari dan Februari, lalu Maret terpotong ke sisa 7,2 juta. Bila mesin membulatkan sisa umur atau menghentikan cicilan menurut hitungan bulan, `DOCKING_AMORT` minibus Maret berbeda.
13. **K-28a, urutan dan batas.** Urutan: pelepasan (K-28b) dulu, lalu penyusutan saldo pembuka dengan batas min(sisa pembuka; nilai buku awal − dilepas), lalu penyusutan pembelian baru dengan batasnya. Nilai buku per unit = seluruh nilai buku kelas ÷ seluruh unit kelolaan (saldo pembuka dan pembelian baru tercampur): 5.654 juta ÷ 22 = 257 juta. Setelah 2 unit dilepas, cicilan saldo pembuka tetap 50 juta dan cicilan pembelian tetap 56 juta. Kedua batas tidak pernah mengikat di skenario ini.
14. **K-28a, unit dibeli Januari** disusutkan mulai Januari (56 juta) walau baru beroperasi Februari; unit kelolaan akhir Januari sudah 22.
15. **K-10 lawan K-28b.** Unit keluar armada (pecahan, tiap bulan) tidak mengurangi unit kelolaan atau nilai buku; 2 unit kelolaan yang dilepas Februari tidak mengurangi unit armada. Dua hitungan itu sengaja tidak direkonsiliasi, sesuai kebijakan.
16. **K-29 dan K-30.** Porsi variabel pool SEMI dipilih penyusun: SDM tidak langsung 20%, pemeliharaan pool 40%, utilitas pool 50%. Pool 3 memuat penyusutan register PABRIK **dan** penyusutan hak guna sewa lahan pool (tujuan PABRIK, mulai Februari).
17. **K-31.** Bagian tetap kesembilan pool (termasuk SDM tidak langsung, staf armada, penyusutan armada) terkena faktor serap. Utilisasi memakai hari sewa armada sendiri (hari kalender) dibagi unit-hari siap (hari kerja). Terpengaruh: `IDLE`, `OVH_ARMADA`, `L1.15.HPP` Februari.
18. **K-29a.** Bagian bertarif = tarif × jumlah unit-hari siap × indeks inflasi bulan itu; ikut pool tunai, akrual, PPN masukan, utang lain-lain. Tarif utilitas Maret tidak ditulis (kosong), bukan nol.
19. **K-52, K-56.** Upah harian dan premi awak dikalikan indeks upah; masuk dasar utang gaji LANGSUNG; tidak masuk dasar BPJS, THR, bonus. `L2.E6.UPAH_VARIABEL` = harian + premi sesudah indeks.
20. **K-40.** Pengiriman memakai seluruh volume jenis sewa (termasuk yang dilayani pihak ketiga).
21. **K-54.** Bonus dibayar Februari: saldo awal Februari + akrual Februari, lalu Maret mengakru lagi. Faktor bonus berbeda antarkelompok (0,5 dan 1).
22. **K-65.** `SISA_MASA_AWAL` = 2: saldo pembuka 6 juta diamortisasi 3 juta di Januari dan Februari, nol di Maret. Pembayaran baru memakai `MASA_MANFAAT` 12.
23. **K-71.** Januari: kekurangan kas 854 juta, sisa plafon 700 juta, ditarik 700 juta, kas akhir 845,9 juta (di bawah kas minimum). Tafsiran: kas boleh di bawah minimum bila plafon habis.
24. **K-82, K-84, K-85, K-95, K-96, K-102 (bertanda).** Saldo PPN Januari −89,1 juta dan utang PPh Februari −28,2 juta serta Maret −44,5 juta **tetap di liabilitas modal kerja** sebagai angka negatif; tidak ada yang dipindah ke aset modal kerja. Saldo pajak tangguhan Maret −3 juta **mengurangi jumlah aset**; jumlah liabilitas tidak memuat pajak tangguhan. Ini berbeda dari pola OPS-31.
25. **K-83.** Rugi fiskal awal 60 juta diisi `*` dan dikurangkan dari penghasilan kena pajak kumulatif tiap bulan. Februari rugi, sehingga beban pajak kini −23,8 juta.
26. **K-84.** Pelunasan PPh 29 Maret 25 juta mengurangi saldo yang sudah lebih bayar (rekaan; hanya untuk menguji input itu). `AKUN:UTANG_PPH` = saldo awal + beban kini kumulatif − PPh 29 kumulatif; `AKUN:PPH25` = angsuran kumulatif (pola KONTRAK butir 9).
27. **K-103.** Arus kas operasi dikurangi kerugian pengukuran kembali (15 juta, Maret) karena kenaikan liabilitas imbalan kerja itu nonkas; dan dikurangi laba (ditambah rugi) pelepasan register serta unit kelolaan. Terbukti lewat uji kas metode langsung.
28. **K-45.** Dua departemen (`keuangan`, `SDM dan umum`); `TI_DASAR` diisi di keduanya. Biaya bersama 20 juta × 25% = 5 juta, tunai, tanpa PPN, tanpa akrual.
29. **Ditulis dua kali** (pola OPS-31): saldo pembuka aset register di `isian.csv` (`L1.11.HARGA_AWAL`, `AKUM_AWAL`) dan `saldo_awal.csv` (`L1.11.HARGA`, `AKUM`); tujuan aset, tujuan sewa, dan jenis fasilitas di atribut `anggota.csv` dan di `isian.csv`. Kelompok input **hanya** di atribut anggota `m`.
30. **Saldo pembuka modal kerja** (piutang, utang, akrual, utang gaji dan BPJS, kasbon, piutang klaim) adalah angka rekaan bulat, tidak diturunkan dari rumus hari.
31. **Di luar syarat bagian P, sengaja ditambahkan**: provisi, pengukuran kembali, pesangon, pajak tangguhan sampai negatif, uang muka pelanggan dan pemasok, setoran modal, pencairan pinjaman, rugi fiskal awal, PPh 29, biaya bersama, bonus dibayar, komisi dan pengiriman lapis umum.

## C. Syarat skenario bagian P

Kesembilan belas syarat terpenuhi; bukti angka ada di `KUNCI.md` bagian 8. Tidak ada syarat yang gagal. Semua pembagi wajib tidak nol; setiap kelas punya unit tersedia, hari siap, sopir per unit, kursi, hari sewa, dan km total lebih dari nol tiap bulan (diuji dengan `assert`).

## D. Belum selesai atau tidak teruji oleh skenario ini

1. Dua batas "paling banyak" penyusutan unit baru (K-28a) dan batas min(isian; unit kelolaan) dengan unit kelolaan positif (K-28b) tidak pernah mengikat; yang teruji hanya kasus unit kelolaan nol.
2. Jumlah dibeli tidak pernah menyentuh batas nol (K-22). Utilisasi tidak pernah di atas 1. Layanan per unit-hari siap selalu 1, jadi pembagi K-31 tidak teruji dengan angka lain.
3. Tidak ada input berkelompok `LAIN`; pembelian unit bus nol; pelepasan aset register bertujuan PABRIK tidak ada (yang dilepas bertujuan JUAL).
4. Tidak teruji: valas, input skenario L1.17, derivatif, kas dibatasi, dana talangan, blok K-17, PPh final, `HC_KHUSUS`, sewa dengan saldo pembuka.
5. Hanya tiga bulan BP; varians dan pembanding aktual tidak teruji. Pos analisis bagian O tidak masuk kunci.
6. `KUNCI.md` dibangkitkan skrip dari hitungan pecahan yang sama dengan `kunci.csv`; ia memperlihatkan aritmetikanya tetapi bukan hitungan kedua. Pemeriksaan yang benar-benar terpisah: 105 identitas di `KUNCI.md` bagian 7, kas metode langsung, dan neraca saldo dari baris `AKUN:`.
7. `AKUN:HPP`, `AKUN:VARIANS`, `AKUN:ARM_INPUT_LAIN`, `AKUN:SALDO_LABA` tidak ada di `kunci.csv`.
