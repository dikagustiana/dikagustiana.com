# CATATAN PENYUSUN KUNCI PRD-23

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_prd23/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`). Masukan dipakai apa adanya (tidak diubah); desimal panjang (mis. jam orang kabel daya di stranding 0,071428571429; jam mesin 0,000166666667) dipakai persis sebagai pecahan desimal, bukan dibulatkan ke 1/14 atau 1/6000.

## Tafsiran atas kalimat yang ambigu atau kurang

1. **K-65 saldo pembuka biaya dibayar di muka.** Sisa masa saldo awal kosong, jadi saldo pembuka 20.000.000 ÷ masa manfaat 12 = 1.666.666,67 per bulan mulai Januari, ditambah 48.000.000 ÷ 12 = 4.000.000 dari pembayaran Januari. Berpengaruh: beban umum, PREPAID, aset modal kerja, arus kas operasi.
2. **K-22a dan K-56/K-58 biaya shift tambahan.** Jam satu shift memakai persen henti stasiun yang sama dengan K-20 (bagian setup dihitung dari jam kotor shift dasar). Maret: kekurangan 179,68 jam ÷ jam satu shift ⇒ dibulatkan ke atas 1 shift; biaya 95.000.000 × indeks upah 1,065. Biaya shift masuk upah harian ke lapis umum, dasar utang gaji LANGSUNG, dan biaya SDM LANGSUNG, tetapi tidak dasar BPJS. Berpengaruh: UPAH_HARIAN, utang gaji, upah produk kabel, HPP Maret.
3. **K-22 jam orang golongan PANEL.** Jam teknisi + jam perbaikan (60 + 4) per unit masuk dipakai hanya di perakitan dan FAT panel; isian jam orang per produk × stasiun tidak ada untuk stasiun itu. Jam estimasi tidak dipakai.
4. **K-29/K-31 pool 1 bersifat SEMI tanpa porsi variabel** diperlakukan seluruhnya tetap (sesuai K-30); bagian gerak pool 4–6 tidak ikut faktor serap. Beban menganggur hanya Februari (faktor serap 0,94171).
5. **K-85 saldo pajak tangguhan kosong** dibaca nol di setiap bulan (K-04), jadi beban pajak tangguhan nol.
6. **K-63 kendaraan distribusi.** Akumulasi register 288.000.000 dipakai apa adanya walau tidak sama dengan 48 bulan × 6.250.000; penyusutan Januari–Februari 6.250.000, Maret nol, laba pelepasan = 420.000.000 − (720.000.000 − 300.500.000) = 500.000.
7. **Baris AKUN di kunci.csv.** Mengikuti pola kunci PRD-03: UTANG_PPN = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif) dan PPN_MASUK = PPN masukan kumulatif (bruto per akun); UTANG_PPH = −(saldo awal + beban pajak kini kumulatif) dan PPH25 = angsuran kumulatif. AKUN:SALDO_LABA **tidak** ditulis (perlakuan TB atas saldo laba ketika akun laba rugi dikumulatifkan tidak dijelaskan). Akun laba rugi kumulatif Januari s.d. bulan itu, debit positif (O.2); akun bernilai nol yang disebut O.2 ditulis nol.
8. **K-40 pengiriman** memakai volume dikirim sebelum retur, meter dan unit dijumlah apa adanya; **pool 9** menjumlah volume produksi lintas satuan (K-29).
9. **kunci_rinci.csv**: semua kombinasi anggota ditulis, termasuk nol untuk stasiun yang tidak dilewati; UTIL_PENENTU dan FAKTOR_SERAP sebagai pecahan; SHIFT_AKTIF bilangan bulat; HC_STASIUN memakai shift dasar + shift dibuka. Pembulatan setengah menjauhi nol, 6 desimal.
10. **K-71 revolver**: Januari kelebihan kas melunasi 1.401.311.713 dari saldo 1.500.000.000; Februari sisanya 98.688.287 lunas; Maret ditarik 2.971.727.719 (THR dibayar, piutang naik, dividen).

## Syarat bagian P
Menurut tambahan mandor, bagian P tidak memuat syarat skenario dan masukan sudah ditetapkan; tidak ada syarat yang dinilai. Pembagi di P(b) tidak ada yang nol di jalur laporan (diperiksa: semua stasiun berjam tersedia positif, semua pool berbasis positif, semua bahan dan produk berpembagi rata-rata positif).

## Pos yang dilewati / belum selesai
Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati. Yang tidak teruji oleh masukan ini: skenario SKEN_*, valas, harga USD, PPh 29, provisi, uang muka, pengukuran kembali imbalan kerja, biaya bersama antarentitas, blok netral K-17 (semua nol).

## Pemeriksaan sendiri
tb_awal berjumlah nol dan selaras per akun dengan saldo_awal; neraca pembuka dan tiap bulan seimbang (selisih 0); kas akhir = kas awal + arus kas bersih dan sama dengan kas metode langsung; pool habis teralokasi + beban menganggur; upah langsung habis terbagi; mutasi bahan, WIP, barang jadi menutup; semua id isian ada di DAFTAR-INPUT, id saldo_awal di POS-SALDO, pos kunci di POS-LAPORAN/AKUN-TB, id kunci_rinci = POS-RINCI.

## Revisi 11
Skrip: `tb11.py` (baru), `tulis.py` dan `kunci_md.py` (ditambah). `hitung.py` tidak diubah; salinan kunci dan skrip lama ada di `/home/claude/skenario_prd23/kunci/lama10/`. Tidak ada K-nn yang berubah di hitungan.

- **Akun ditambah: `AKUN:BIAYA_DISERAP`** = minus kumulatif (upah langsung per produk K-33 + energi proses K-28 + overhead per produk K-32/K-29a), menurut produksi, tanpa bahan dan tanpa kapasitas menganggur. Saldo: Januari -1.479.726.537; Februari -2.923.192.176; Maret -4.575.905.527.
- **KAPITALISASI_BIAYA** nol (K-17) dan tidak ditulis sebagai baris nol, sesuai arahan revisi 11 untuk paket `tb`.
- **Kontrol TB** (pecahan penuh, tiap bulan, semuanya tepat nol): jumlah akun neraca (dengan saldo laba akhir); jumlah akun laba rugi = minus laba bersih kumulatif + IDLE (-360.365.647; -441.655.597; -1.155.032.412); BIAYA_DISERAP lawan akun menurut sifat dikurangi IDLE; beban pokok lawan bahan, biaya diserap, dan kenaikan barang dalam proses dan barang jadi.
- **Bukti tidak ada yang ikut berubah**: dibandingkan baris demi baris dengan kunci lama, 408 baris lama `kunci.csv` (123 baris pos laporan) sama semua dan hanya 3 baris BIAYA_DISERAP yang bertambah; `kunci_rinci.csv` (870 baris) sama persis.
- **AKUN:SALDO_LABA** tetap tidak ditulis, seperti di kunci lama. Bagian O kini menyebut isinya (sudah memuat laba tahun berjalan), dan kontrol neraca memakai isi itu; daftar perubahan revisi 11 hanya meminta baris akun pengurang beban.
- Tafsiran baru yang berisiko: tidak ada. Berkas terlarang: tidak ada yang dibuka; daftar isi folder paket sempat menampilkan nama berkas dan folder terlarang, isinya tidak dibaca. `masukan/` tidak berubah.
