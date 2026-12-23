# CATATAN PENYUSUN KUNCI: PRD-45 (REKAAN)

Bahan yang dibaca: kartu tugas `tugas/kunci-PRD-45.md`, `tugas/TAMBAHAN-KUNCI-G.md` (bagian untuk penyusun kunci), `KONTRAK.md`, `KEBIJAKAN.md` PRD-45, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv` PRD-45 (hanya dibaca, tidak diubah), serta pola PRD-01 (`skenario_prd01/hitung.py`, `tulis.py`, `kunci_md.py`, `kunci.csv`, `CATATAN-PENYUSUN.md`). Skrip: `/home/claude/skenario_prd45/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (masukan dibaca langsung dari CSV, tidak diketik ulang).

## A. Independensi

1. Tidak ada `registry-*.csv`, folder `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `kartu/`, `specs56/`, folder `keluaran*`, `CATATAN-PAKET.md`, berkas lama di `skenario_prd45/`, isi `/tmp`, berkas `.xlsx`, atau skrip banding yang dibuka, dicari, atau dijalankan.
2. Pengakuan: saat membaca `TAMBAHAN-KUNCI-G.md`, perintah cetak saya menampilkan seluruh berkas, termasuk empat baris bagian "Pelajaran gelombang 1" (untuk penulis kebijakan) yang seharusnya tidak dibaca. Isinya: definisi pos rinci harus menyebut yang termasuk dan tidak (contoh: upah harian/borongan engine tidak memuat biaya shift), bagian O harus memuat isi akun TB laba rugi, dan larangan penyusun kunci memakai keluaran mesin di /tmp. Hal yang sama sudah dinyatakan tegas di KEBIJAKAN PRD-45 (K-22a, K-33, O.2, O.3), jadi tidak ada tafsiran yang berubah karenanya. Tidak ada angka atau rumus di bagian itu.

## B. Kalimat kebijakan yang ambigu atau kurang, tafsiran yang dipakai

1. **Jam mesin crushing per ton.** Masukan memuat `0.007692307692` dan `0.008333333333` (bukan 1/130 dan 1/120). Dipakai apa adanya sebagai desimal eksak. Pengaruh ke jam mesin dan utilisasi sangat kecil (< 1e-9 relatif), tetapi bisa menggeser digit ke-6 pos rinci jam dan utilisasi bila mesin memakai pecahan lain.
2. **K-22a shift tambahan.** Kekurangan ÷ jam satu shift, dibulatkan ke atas, dibatasi shift cadangan; hanya bila shift cadangan > 0. Jam satu shift memakai jumlah lini tahap itu. Terpengaruh: `SHIFT_AKTIF`, `BIAYA_SHIFT`, upah langsung, utang gaji (Feb, Mar).
3. **Biaya shift di SDM.** Ditambahkan ke upah harian/borongan LANGSUNG (lapis umum) dan ke dasar utang gaji; tidak ke BPJS, THR, bonus; tidak ke `UPAH_VARIABEL` engine. Akun `UPAH_HARIAN` memuatnya.
4. **K-39 dan K-39a, cadangan tersisa.** Dipakai angka cadangan yang diisi untuk bulan itu, tanpa dikurangi ROM bulan itu. Tarif deplesi memakai saldo awal bulan + pengeluaran bulan itu; beban reklamasi per ton memakai saldo provisi awal bulan (sebelum akresi dan pencairan bulan itu). Terpengaruh: `TARIF_DEPLESI`, `TUTUP_TON`, deplesi, penambahan provisi, beban pokok.
5. **K-65 prepaid.** Cicilan saldo pembuka = 200 jt ÷ 12 (sisa masa kosong), dibatasi sisa saldo pembuka (tidak mengikat dalam 3 bulan); pembayaran Januari 240 jt ÷ 12 mulai Januari.
6. **K-63 pelepasan kendaraan (Maret).** Tanpa penyusutan Maret; harga dan akumulasi akhir Februari (2.000 jt; 860 jt) dihapus; rugi 40 jt di lain-lain. Penyusutan aset lama berhenti menurut tanggal register + umur (bukan menurut nilai buku); akumulasi pembuka crusher (8 miliar) lebih kecil dari penyusutan teoretis sejak 2022-06, tetapi tetap dipakai apa adanya.
7. **PPN masukan tidak dapat dikreditkan (5%).** Tidak dibebankan ke mana pun; utang usaha dan utang lain-lain memakai faktor (1 + 11% × 95%) sesuai K-91/K-92. Pemeriksaan kas metode langsung memakai anggapan yang sama (pola PRD-01).
8. **Pos rinci harga.** `HARGA_DAFTAR` sebelum skenario harga (O.3); `HARGA_BAHAN` sesudah skenario bahan. Semua skenario kosong, jadi tidak berpengaruh di masukan ini.
9. **Akun TB neraca PPN dan PPh (KONTRAK butir 9).** `UTANG_PPN` = −(saldo awal + PPN keluaran kumulatif − setoran kumulatif), `PPN_MASUK` = PPN masukan kumulatif; `UTANG_PPH` = −(saldo awal + beban pajak kini kumulatif), `PPH25` = angsuran PPh 25 (+ PPh 29, nol) kumulatif. Jumlah keduanya = saldo bertanda di laporan.
10. **Akun TB laba rugi (O.2).** Kumulatif sejak Januari, debit positif. `HPP` hanya beban pokok kedua produk. `OVH_LISTRIK/AIR/PEML_MESIN` = dasar + bagian mengikuti kegiatan. `PENY` tanpa hak guna dan deplesi. `LABA_JUAL_ASET` = −laba (rugi Maret tampil +40 jt). `LAIN_LAIN` = −10 jt (Feb). Akun GA_ yang nol tidak ditulis kecuali tiga yang terisi.
11. **Akun yang sengaja tidak ditulis.** `SALDO_LABA` dan `AKUM_OCI` di TB: kebijakan tidak menyebut apakah akun saldo laba TB bergerak oleh dividen atau tetap di saldo pembuka selama tahun berjalan; dilewati. Pos laporan `L1.13.SALDO_LABA` tetap ditulis (awal + laba bersih − dividen).
12. **K-22 jam mesin penggalian.** Nol; jam tersedia penggalian tetap dihitung (2 shift × 3 lini) dan ditulis di `JAM_TERSEDIA`.
13. **K-29a dan K-66.** Bagian mengikuti kegiatan pool 4–6 masuk dasar akrual, PPN masukan, dan utang lain-lain; beban olah dan jual produk ikutan, pengiriman, dan promosi tidak masuk dasar akrual.
14. **K-23b.** Produk ikutan satu jenis dari dua tahap; target stok Maret memakai ton terbentuk Maret sendiri (K-03).

## C. Syarat P

Bagian P kebijakan ini tidak memuat syarat skenario (masukan sudah ditetapkan). Pernyataan kebijakan tentang masukan terbukti di hitungan: crushing tahap penentu ketiga bulan; utilisasi Feb 1,039 dan Mar 1,021 (> 1); satu shift dibuka Feb dan Mar, nol di Jan; faktor serap Jan 0,9447 (< 1), Feb dan Mar 1; saldo PPN akhir positif tiap bulan; rekening koran pembuka dilunasi Januari; semua pembagi tanpa penjaga positif.

## D. Belum selesai atau tidak teruji

1. Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati.
2. `KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv`; pemeriksaan yang benar-benar terpisah hanya identitas (83 butir: neraca, kas metode langsung, neraca massa, mutasi barang jadi/ikutan/jasa/properti/provisi/royalti, alokasi habis), semuanya nol.
3. Tidak teruji oleh masukan ini: skenario L1.17, valas, cabang PPN/PPh lebih bayar, shift cadangan yang mengikat, pergantian tahap penentu, basis alokasi nol, revolver menyentuh plafon, pajak tangguhan, OCI, uang muka, provisi umum.

## Revisi 11 (jenis `tb`)

- **Bahan:** `REVISI-11-KEBIJAKAN.md`, bagian O.2, dan K-28, K-31 sampai K-34 di `KEBIJAKAN.md`. K-nn yang kalimatnya berubah (K-17, K-34, K-95) tidak mengubah hitungan. Skrip lama dijalankan dulu tanpa perubahan dan menghasilkan kunci lama byte demi byte. Salinan kunci dan skrip lama: `/home/claude/skenario_prd45/kunci/lama10/`.
- **Akun yang ditambah:** `BIAYA_DISERAP` = −(upah langsung + energi proses + overhead per produk), dari komponen yang sudah ada di `hitung.py`. Tidak memuat biaya jasa kontraktor, beban kapasitas menganggur, atau kredit produk ikutan. Saldo kumulatif: Januari -1.452.902.936; Februari -3.190.710.037; Maret -5.057.626.276. Jumlah bulanannya sama persis dengan pemeriksaan silang di `REVISI-11-KEBIJAKAN.md`.
- **Akun nol:** `K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN` nol menurut O.2 dan tidak ditulis.
- **Kontrol TB (pecahan penuh, `kontrol_tb` di `tulis.py`):** jumlah akun neraca tepat nol di ketiga bulan; jumlah akun laba rugi tepat = −laba bersih kumulatif + saldo `IDLE` di ketiga bulan (laba bersih bulanan 5.149.773.687; 3.469.159.886; 6.726.902.108; saldo `IDLE` 33.001.214; 33.001.214; 33.001.214). `SALDO_LABA` dan `AKUM_OCI` tetap tidak ditulis di kunci (butir B.11); untuk kontrol keduanya diisi dari saldo neraca akhir bulan (saldo laba termasuk laba berjalan, sesudah dividen). Kontrol 1 menutup dengan isi itu.
- **Bukti tidak ada yang ikut berubah:** semua 381 baris `kunci.csv` lama sama, ditambah 3 baris baru; `kunci_rinci.csv` sama byte demi byte; masukan tidak disentuh.
- **Tafsiran berisiko baru:** tidak ada; definisi akun cukup jelas dan kedua kontrol menutup tepat.
