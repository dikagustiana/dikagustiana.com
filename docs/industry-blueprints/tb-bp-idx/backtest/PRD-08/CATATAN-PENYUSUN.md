# CATATAN PENYUSUN KUNCI PRD-08

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Skrip: `/home/claude/skenario_prd08/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Masukan dibaca apa adanya dari `masukan/` (tidak diubah; porsi kanal 34 desimal dipakai sebagai pecahan eksak).

## 1. Bahan yang dibaca
`KONTRAK.md`; `PRD-08/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv`; pola `PRD-01/kunci.csv`, `kunci_rinci.csv` (kepala berkas) dan `skenario_prd01/hitung.py`, `tulis.py`, `kunci_md.py`. Tidak ada registry, rumus, mesin, keluaran mesin, `paket/`, `tertutup/`, `CATATAN-PAKET.md`, atau `skenario_prd08/tulis_masukan.py` yang dibuka.

## 2. Kalimat kebijakan yang ambigu atau kurang, tafsiran, dan pos yang terpengaruh

1. **Akun TB laba rugi menurut sifat (O.2).** O.2 mendefinisikan akun sifat (GAJI_POKOK, UPAH_HARIAN, THR, BPJS_*, ENERGI, OVH_*, OVH_T_*) di samping akun fungsi (HPP, IDLE, BEBAN_DEPLESI, SUSUT_PERS). Kedua jenis ditulis sebagai arus kumulatif sesuai definisi O.2, tanpa kontra kapitalisasi. Bila mesin menyajikan TB laba rugi dengan cara lain (mis. hanya akun fungsi), selisihnya di baris `AKUN:` sifat, bukan di pos laporan. `AKUN:SALDO_LABA` tidak ditulis (tidak jelas apakah TB memindah laba berjalan; pola PRD-01 juga tidak menulisnya).
2. **Akun TB PPN dan PPh (KONTRAK butir 9).** `AKUN:UTANG_PPN` = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif) dan `AKUN:PPN_MASUK` = PPN masukan kumulatif; `AKUN:UTANG_PPH` = −(awal + beban pajak kini kumulatif) dan `AKUN:PPH25` = PPh 25 kumulatif (pola PRD-01). Pos laporan `L1.13.SALDO_PPN` dan `L1.13.UTANG_PPH` tetap saldo neto bertanda (K-82, K-84, K-96).
3. **Basis luas pool 3 dan 5 E4 (K-129).** Dipakai harfiah: luas kolam ditebar bulan itu, jadi seluruh alokasi pool penyusutan tambak dan pemeliharaan kolam jatuh ke kohort yang menebar (Jan tradisional, Feb intensif, Mar ikan). Memengaruhi L2.E4.OVH_H, BIO_BIAYA, KEMATIAN_RP, HPP_KG, dan seterusnya.
4. **Harga bahan tambak sendiri E3 (K-25).** Pos rinci pembentuk lapis khusus tidak dihitung; harga = biaya rata-rata per kg E4 bulan itu × (1 − reject) ÷ (1 − reject), dengan reject bahan sendiri kosong. Skenario harga dan bahan nol, jadi penetralan tidak menguji apa pun.
5. **Kuantitas antar-engine (K-242).** Eliminasi memakai sisi E4 (volume jual × porsi kanal), pembelian E3 memakai sisi E3. Selisih kg ≈ 10⁻²³ dan Rp ≈ 10⁻¹⁹ (dari porsi 34 desimal), jadi pembelian bersih pemasok luar sama dengan pembelian bahan E3 tanpa bahan sendiri, ditambah pembelian E4. Kecocokan kg sampai 10⁻²³ juga memastikan secara independen bahwa alur E4 (populasi → panen → stok hasil) dan alur E3 (rencana barang jadi → rendemen → porsi bahan) dihitung dengan cara yang sama seperti penyusun masukan.
6. **Amortisasi saldo pembuka biaya dibayar di muka (K-65).** Sisa masa saldo awal kosong, jadi saldo pembuka Rp30 jt ÷ masa manfaat yang diisi (12) = Rp2,5 jt per bulan, ditambah 60 jt ÷ 12 untuk pembayaran Januari. Memengaruhi beban umum, AKUN:AMORT_PREPAID, PREPAID.
7. **Penyusutan aset lama (K-62).** Akumulasi pembuka register tidak sama dengan tarif × bulan berjalan sejak tanggal register (mis. lini pembekuan: 60 bulan × 75 jt = 4,5 M, register 3,6 M). Penyusutan bulanan tetap (harga − nilai sisa) ÷ umur selama bulan ke-n sejak tanggal register belum melewati umur; akumulasi awal dipakai apa adanya.
8. **Ekor-hari dan biaya per ekor memakai ekor masuk bruto (K-120, K-135).** Ditulis eksplisit di kebijakan, diikuti; benur ditolak saat tiba masuk beban kematian lewat ekor mati.
9. **Bobot kohort yang menebar (K-121).** Bobot dan umur di bulan tebar memakai rumus benur × porsi bulan, tanpa rata-rata dengan populasi lama (di masukan ini populasi lama selalu nol di bulan tebar, jadi tidak teruji).
10. **Stok hasil di bulan tanpa panen (K-136b).** Target = kg masuk bulan itu × hari stok ÷ hari kalender = 0, jadi seluruh stok awal dikurangi susut terjual (udang Februari, ikan Maret). Harga transfer bulan itu = biaya rata-rata stok awal.
11. **L2.E4.PANEN_KG.** Label POS-RINCI menyebut "atau diafkir", tetapi O.1 menyatakan tidak termasuk ekor dibuang; diikuti O.1.
12. **Jam tersedia teknisi kolam (K-123a)** memakai hari kerja (hari kalender − hari libur), bukan hari kalender dikurangi hari kolam kosong.
13. **Kapur per ekor masuk (K-124)** = isian `L3.PRD08.PERSIAPAN_M2` (indeks h|m) ÷ kepadatan kohort; dikali ekor masuk bruto.
14. **Biaya SDM LANGSUNG yang dibagi (K-52, K-241).** Memuat upah harian dan borongan E3, biaya shift E3, dan upah jam kurang E4, lalu 25% ke kohort (jam orang) dan 75% ke produk (jam orang). Urutan hitung tidak melingkar karena upah harian kedua engine hanya bergantung pada volume.
15. **Rekening koran (K-71).** Januari kas sebelum revolver di atas kas minimum, jadi seluruh saldo 1,5 M dilunasi; Maret ditarik 943.630.430 untuk mengembalikan kas ke 2,5 M.

## 3. Syarat bagian P yang tidak terpenuhi
Tidak ada "syarat skenario" untuk gelombang ini (TAMBAHAN, butir penyusun kunci 1). Pernyataan fakta di kebijakan yang diperiksa dan cocok dengan hitungan: utilisasi rata-rata kolam 0,5566 / 0,6701 / 0,7507; utilisasi pembekuan di atas 1 hanya Februari dan satu shift dibuka hanya Februari; faktor serap di bawah 1 hanya Januari di kedua engine; jam kurang hanya kolam ikan Januari dan Maret; transfer kg dan Rp nol; tidak satu pun pembagi laporan bernilai nol.

## 4. Pos yang dilewati dan yang belum selesai
Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati. Pos memo lapis khusus (O.3) tidak dihitung karena tidak masuk kunci. Tidak diuji oleh masukan ini: semua input skenario (L1.17), valas, plasma, nilai wajar, hasil berulang, provisi, derivatif, uang muka, PPh final, setoran modal, pencairan pinjaman, pengukuran kembali imbalan kerja, rugi fiskal, dan pajak tangguhan (semuanya nol).

## Revisi 11 (jenis `tb`: hanya akun TB)

1. **K-nn yang diubah di hitungan:** tidak ada. Komponen K-28, K-32, K-33, K-132, dan K-133 diambil dari hitungan lama. Yang ditambah hanya akun O.2 `BIAYA_DISERAP`.
2. **Akun baru `AKUN:BIAYA_DISERAP`** (kredit, kumulatif) Januari / Februari / Maret = -1.343.650.837 / -2.856.392.616 / -4.336.889.340. Isi: pabrik pembekuan (upah langsung + energi proses + overhead per produk, sebelum kredit produk ikutan) + tambak, semua kohort (upah langsung + overhead, dikapitalisasi maupun tidak). Rincian per komponen ada di `KUNCI.md` bagian 8. Jumlah yang sama didapat lewat jalan kedua: seluruh biaya SDM LANGSUNG + energi + semua pool kedua engine − beban kapasitas menganggur kedua engine (sama tepat dalam pecahan).
3. **Akun bernilai nol yang tidak ditulis:** `K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN`. Kebijakan menyatakan keduanya nol; tidak ditambahkan sebagai baris nol. Tidak ada akun yang keluar.
4. **Kontrol TB** (di `tulis.py`, presisi penuh, atas semua akun yang ditulis): jumlah akun neraca + saldo laba (termasuk laba berjalan) + OCI = 0 tiap bulan; jumlah akun laba rugi = −laba bersih kumulatif + saldo IDLE tiap bulan, sisa 0. Saldo IDLE Januari / Februari / Maret = 38.458.816 / 38.458.816 / 38.458.816. `SALDO_LABA` dan OCI tetap tidak ditulis sebagai baris `AKUN:`, seperti semula.
5. **Bukti tidak ada yang lain berubah:** 417 baris lama `kunci.csv` (123 baris pos laporan dan 294 baris akun) sama semua dengan salinan lama; hanya 3 baris bertambah. `kunci_rinci.csv` (330 baris) sama byte demi byte. Salinan lama: `/home/claude/skenario_prd08/kunci/lama10/`.
6. **Tafsiran baru yang berisiko:** tidak ada; O.2 menyebut komponennya satu per satu. Pernyataan lama di catatan ini bahwa akun menurut sifat ditulis tanpa akun lawan kapitalisasi tidak berlaku lagi: lawannya sekarang `BIAYA_DISERAP`, dan sisa selisih hanya IDLE.
7. **Berkas terlarang:** isi registry, `paket/`, `tertutup/`, mesin, keluaran mesin, dan skrip pembuat masukan tidak dibuka. Nama folder dan berkas terlarang sempat tampak di daftar isi folder.
