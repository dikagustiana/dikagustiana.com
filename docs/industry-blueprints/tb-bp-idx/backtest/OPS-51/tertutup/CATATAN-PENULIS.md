# CATATAN PENULIS KEBIJAKAN OPS-51 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Dasar dan pemeriksaan sendiri
- Registry L1 dan L2-E5 identik dengan OPS-40; bagian lapis umum disusun dari pola OPS-37 lalu tiap K-nn diperiksa terhadap registry-L1 dan masukan paket ini.
- `hitung_tangan.py` lawan keluaran mesin `/tmp/s7/f/OPS-51` (dibuat mandor; mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel (41 pos × 3 bulan); POS-RINCI 40 pos, 267 dari 267 sel; TB 360 sel (120 akun × 3), 0 beda; seluruhnya 1.104 sel (termasuk baris antara) dibanding, 0 beda. 36 akun TB tidak punya baris di hitung tangan karena bernilai nol di mesin: semua K17_*, enam K5 yang tidak dipakai, KIRIM, VARIANS, PPH_FINAL, UTANG_PPH_FINAL, SELISIH_KURS, DERIVATIF, DERIVATIF_LR, KAS_DIBATASI_LAIN, PIUTANG_TALANGAN.
- Batas bukti: skrip ditulis oleh pihak yang membaca rumus, jadi kecocokannya membuktikan isi hitungan, bukan bahwa kalimat KEBIJAKAN cukup jelas bagi pembaca yang tidak melihat rumus. Itu baru terbukti lewat penyusun kunci.
- `bukti_mutasi.py`: 23 dari 23 mutasi mengubah pos kunci di hitung tangan (bendera peniru, bukan mesin). Mandor tetap perlu mengujinya dengan mesin.

## K-nn lapis umum yang diubah (†)
K-01, 03, 05, 07, 08, 09, 40–45, 50, 52, 54, 55, 56, 58, 60–66, 71, 80–86, 90–96, 100–104. Pokok: PPN nol di kedua sisi tetapi dasar pembelian non-bahan tetap dihitung; uang pangkal diterima di muka di liabilitas modal kerja; dasar piutang dikurangi uang pangkal yang diperhitungkan; saldo PPN, utang PPh, dan pajak tangguhan bertanda.

## Blok shift dan tarif pool
Engine E5 tidak punya blok shift. Tarif pool listrik, air, dan pemeliharaan peralatan ketiganya diisi dan teruji.

## Keraguan atas rumus (urut penting)
1. **Uang pangkal ditagih dua kali** (celah 2 CATATAN-PAKET). `L3.OPS51.TARIF_EFEKTIF` memasukkan `UP_BULAN` untuk semua siswa, sedangkan `IF_DASAR_PIUTANG` hanya mengurangkan `DIAKUI_MUKA` (cicilan penerimaan sejak Januari 2027). Bagian uang pangkal di pendapatan neto kursi sekitar Rp220 juta per bulan, yang dikurangkan hanya Rp9,1; 11,2; dan 12,6 juta. Selisihnya ditagih lagi; saldo pembuka uang pangkal Rp3,75 miliar tidak pernah turun. Kas, piutang, dan liabilitas terlalu besar.
2. **Uang pangkal diterima dari calon yang ditolak dan tanpa potongan** (celah 4 CATATAN-PAKET). `UANG_PANGKAL_TERIMA = UANG_PANGKAL * SISWA_BARU`, sebelum penjatahan kursi; di pendapatan bagian uang pangkal justru terkena `POTONGAN_PCT`.
3. **Honor jam lebih terhitung dua kali di pos memo guru.** `F_GURU` dan `BIAYA_GURU_KURSI` = `UPAH_T[kursi]` + terisi × `HONOR_PER_KURSI`, padahal `UPAH_T` sudah memuat seluruh biaya SDM LANGSUNG termasuk upah borongan. Kelebihan Januari Rp14,4 juta; tambahan itu juga tanpa indeks upah. Laba rugi laporan tidak terkena.
4. **Honor pelatih dan honor guru ikut terbagi ke asrama.** `UPAH_T` membagi semua upah LANGSUNG menurut jam orang; beban pokok ekstrakurikuler nol, sehingga margin per kegiatan dan `MARGIN_KEGIATAN` terlalu besar, dan beban pokok asrama memikul honor pelatih dan jam lebih.
5. **Hari tutup asrama tidak berpengaruh.** `PUTARAN_BULAN = 1 / HARI_JUAL` dikali `HARI_JUAL` di `KAP_BULAN`; isian 3 hari di Maret tidak mengubah angka apa pun kecuali hari jual dan putaran.

Keraguan lain (lebih kecil):
- Honor jam lebih mengikuti siswa terisi, bukan jumlah rombongan. Bila kursi tidak penuh, biaya terlalu kecil dibanding jam lebih × rombongan (Februari dan Maret).
- `TERJUAL` membatasi siswa lama dan siswa baru pro rata; siswa lama ikut "ditolak" di Januari.
- `SISWA_AWAL` isian bulanan, tidak tersambung ke siswa terisi bulan lalu (celah 1 CATATAN-PAKET).
- `OKUPANSI_TOTAL` menjumlah kursi dan tempat tidur; penghuni asrama terhitung dua kali. Demikian juga unit terjual ke lapis umum (tidak berakibat karena ongkos kirim kosong) dan pembagi `BIAYA_PER_KURSI`.
- Volume katering hanya dari siswa di kursi; penghuni asrama tidak menambah katering.
- `HC_HARIAN` 2 orang tidak menimbulkan biaya karena tidak ada tipe berbasis JAM.
- `F_GEDUNG` berlabel penyusutan gedung, isinya nilai buku seluruh aset (`JUMLAH_a(NILAI_BUKU)`), termasuk kendaraan dan peralatan kantor.
- `F_BEBAN_KEGIATAN` tidak memuat gas katering, dan honor pelatihnya tanpa indeks upah.
- `F_SPP + F_PANGKAL` tidak sama dengan pendapatan kursi (celah 3 CATATAN-PAKET).
- `F_SPP` membagi dengan `TARIF_EFEKTIF` tanpa penjaga; `SPP_EFEKTIF` memakai penjaga.
- Pemakaian bahan tidak punya akun beban di TB (`PAKAI_RP` berakun persediaan, `HPP` tidak dipakai).

## Catatan atas masukan dan CATATAN-PAKET (tidak diubah)
- CATATAN-PAKET menulis laba bersih 0,48; 0,44; 0,30 miliar. Keluaran mesin terkini dan hitung tangan: 472,1; 432,5; 311,9 juta. Catatan itu tampaknya dari registry lama; penyebab persisnya tidak saya telusuri.
- Akumulasi pembuka perlengkapan kelas (3,0 miliar lawan 47,9 juta × 66 bulan = 3,16 miliar) dan kendaraan (190 lawan 206 juta) lebih kecil dari jadwal garis lurus. Tidak mengubah hitungan tiga bulan ini, kecuali laba pelepasan kendaraan yang memakai akumulasi register apa adanya.
- Porsi kena PPN nol untuk semua golongan, termasuk buku dan seragam, adalah asumsi masukan; tidak saya periksa ke peraturan.

## Mutasi yang hanya tertangkap sebagian kunci
- Hanya kunci rinci: "upah langsung dibagi menurut jam alat" dan "bagian listrik mengikuti kegiatan dibagi menurut unit terjual" (memindahkan biaya antarjenis; jumlahnya tetap).
- "faktor serap tanpa okupansi normal": akun TB `IDLE` dan kunci rinci; beban pokok laporan tetap.
- "dasar tagihan tidak dikurangi pembayaran di muka yang diperhitungkan" dan "beban kapasitas menganggur tidak masuk beban pokok": hanya pos laporan dan akun TB, tidak ada pos rinci.
- 18 mutasi lain mengubah pos laporan dan pos rinci.

## Cabang tak teruji (masukan ini)
- Seluruh PPN: keluaran, masukan, setoran, dan dasar PPN atas uang pangkal diterima. Mutasi atas `IF_DASAR_PPN` tidak akan terlihat.
- Porsi lulus (nol); klaim pelanggan; potongan asrama; minimum ditagih; unit tidak dapat dijual; permintaan asrama melebihi kapasitas; permintaan nol.
- Uang jaminan, aset kontrak, pungutan, sewa garis lurus, insentif, properti investasi, konsesi, konten, porsi internal.
- Berakhirnya masa uang pangkal (36 bulan) di dalam horizon.
- Upah berbasis JAM; bahan dan energi per kursi atau tempat tidur; harga USD; pembelian terpotong nol; pool tanpa basis; pool asuransi (nol).
- Revolver (penarikan, pelunasan, plafon); pencairan pinjaman; setoran modal; sisa masa saldo awal biaya dibayar di muka.
- Pembayaran bonus; utang PPh negatif, lantai nol PPh, beban pajak kini negatif, rugi fiskal awal; pajak tangguhan negatif; PPh final; talangan; derivatif; kas dibatasi; selisih kurs.
- Ongkos kirim, komisi, listing; aset yang umurnya habis dalam horizon; rugi pelepasan; jumlah orang khusus.
- Semua input skenario L1.17 kosong. Lima baris AKTUAL lapis khusus dan cek-ceknya hanya bermakna di bulan aktual.

Teruji: kursi penuh dengan penjatahan pro rata (Januari), faktor serap terpotong 1 dan di bawah 1 (Maret), batas BPJS Kesehatan dan JP, pemulihan cadangan piutang (Maret), manfaat pajak tangguhan, pembayaran THR.

## Celah registry baru
Belum tercantum di CATATAN-PAKET: keraguan 3 (honor dihitung dua kali di `F_GURU` dan `BIAYA_GURU_KURSI`), 4 (honor pelatih terbagi ke asrama), 5 (hari tutup tanpa akibat), isi `F_GEDUNG`, dan isi `F_BEBAN_KEGIATAN`. Keraguan 4 berlaku juga untuk paket E5 lain yang mengisi honor borongan per layanan; keraguan 5 berlaku untuk paket yang menurunkan putaran dari hari jual.

## Berkas
`bagian_A.md`, `bagian_BE.md`, `bagian_FN.md`, `bagian_OP.md` (digabung berurutan menjadi `../KEBIJAKAN.md`), `hitung_tangan.py`, `periksa_penulis.py`, `buat_pos_rinci.py`, `buat_mutasi.py`, `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md`.

## Revisi 11

Jenis `tb` (`kerja/REVISI-11.md` R-b06 dan R-b15; `kerja/REVISI-11b.md` R-b07 dan R-b11). KEBIJAKAN lama: `KEBIJAKAN-sebelum-revisi11.md`.

**Yang berubah:** K-17 (batas utang kontraktor dan akun bunga dikapitalisasi, laten), K-27 (pemakaian bahan ke akun `HPP`). O.1: `F_GURU` didefinisikan ulang. O.3: biaya guru per kursi. O.2: `HPP` berisi pemakaian bahan, `KAPITALISASI_BUNGA` baru (nol), kalimat kontrol TB. K-24 diperiksa: hanya memuat satuan, jadi tidak diubah.

**Rakitan:** Paket ini dulu tanpa skrip perakit; `gabung.py` baru menyambung keempat potongan apa adanya. Sambungan potongan lama sama byte demi byte dengan KEBIJAKAN lama sebelum disunting. Tidak ada bahan dari paket lain.

**Pemeriksaan** (lawan `/tmp/s7/f/OPS-51`, mesin tidak dijalankan):
- `periksa_rev11.py`: semua cocok. 3.333 sel `hasil.csv` lama dan 360 sel TB lama sama; yang berubah hanya enam sel, `F_GURU` dan `BIAYA_GURU_KURSI`. `HPP` cocok 3 dari 3 bulan lewat dua cara (pemakaian × harga rata-rata; saldo pembuka + pembelian − saldo akhir). Akun neraca nol dan akun laba rugi = − laba kumulatif + `IDLE`, 3 dari 3.
- `hitung_tangan.py` diperbarui: pos laporan 123 dari 123; pos rinci 267 dari 267 sel; akun TB 366 dari 366 (122 akun × 3); 0 beda.

**Mutasi:** 25 baris. Ditambah dua: honor jam lebih dijumlah lagi di `F_GURU` (perilaku lama; hanya tertangkap pos rinci) dan beban bahan kegiatan tidak diakui (mengubah `HPP`). Tidak ada yang diganti. `bukti_mutasi.py`: 25 dari 25 mengubah pos kunci; belum diuji dengan mesin. Semua `lama` terpasang tepat satu kali. `KAPITALISASI_BUNGA` dan batas utang kontraktor tidak bisa dimutasi di sini karena selalu nol.

**Nasib keraguan lama:** keraguan 3 (honor jam lebih terhitung dua kali di pos memo guru) dan butir "pemakaian bahan tidak punya akun beban di TB" selesai. Keraguan lain tetap berlaku.

**Keraguan baru:**
1. Akun `HPP` bernama "Beban pokok penjualan – per produk" tetapi hanya memuat bahan. Pembaca TB bisa mengira itu seluruh beban pokok. O.2 memberi peringatan.
2. `IDLE` masih tanpa akun lawan, jadi jumlah akun laba rugi TB belum sama dengan laba. Menunggu keputusan pemilik (REVISI-11b bagian 5).
3. Batas baru utang kontraktor (E5) hanya melihat tagihan bulan itu: di bulan tanpa tagihan utangnya menjadi nol walaupun hari bayarnya lebih dari sebulan. Laten di paket ini.
4. Honor pelatih masih muncul di dua pos memo: di `F_GURU` (lewat porsi upah langsung kursi kelas) dan penuh di `F_BEBAN_KEGIATAN`. Kedua pos itu tidak bisa dijumlah. Laba rugi tidak terkena.
