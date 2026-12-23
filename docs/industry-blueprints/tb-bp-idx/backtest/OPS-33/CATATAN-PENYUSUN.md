# CATATAN PENYUSUN KUNCI: OPS-33 (REKAAN)

Sumber: `KEBIJAKAN.md`, `masukan/*.csv` (tidak diubah), `DAFTAR-INPUT.csv` dan `POS-SALDO.csv` (hanya untuk mencocokkan id), `POS-LAPORAN.csv`, `POS-RINCI.csv`, `AKUN-TB.csv`, `KONTRAK.md`, dan contoh OPS-31 yang diizinkan. Skrip: `/home/claude/skenario_ops33/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`, `cocok.py`).

## A. Independensi

1. Tidak ada registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `mandor/`, atau `keluaran*` yang dibuka, dan tidak ada mesin hitung yang dijalankan.
2. **Satu kelalaian:** perintah hitung baris memakai pola `OPS-31/*.md`, sehingga `OPS-31/SELISIH.md` (berkas terlarang, paket lain) ikut dibaca oleh `wc`. Yang tampil hanya nama dan jumlah barisnya (31 baris, 412 kata); isinya tidak tampil.
3. `ls` pada `skenario_ops33/` memperlihatkan nama `tulis_masukan.py`; isinya tidak dibuka. Di `TAMBAHAN-KUNCI-G.md` hanya bagian PENYUSUN KUNCI yang dibaca, ditambah judul-judul bagiannya.
4. **KEBIJAKAN memuat angka hasil.** Dokumen itu mencantumkan sejumlah hasil hitungan (penjualan internal, komisi, faktor serap, beban menganggur, beban pokok tiap engine, biaya SDM, sewa, pendapatan bersih). Asalnya tidak disebut; mungkin dari model yang diuji. `cocok.py` membandingkan 69 angka itu dengan hitungan saya: semuanya cocok sejak hitungan pertama yang berhasil jalan, tanpa penyesuaian rumus. Untuk pos-pos itu kunci tidak sepenuhnya buta. Laba bersih, arus kas, jumlah neraca, PPN, PPh, dan saldo modal kerja tidak tercantum di KEBIJAKAN.

## B. Tafsiran yang dipakai

1. **K-25/K-10, target stok gudang Maret.** "Bulan berikut" = kiriman Maret sendiri. Kiriman Maret sudah memakai target stok dapur Maret, yang juga memakai pemakaian Maret (K-03 berlaku di kedua tingkat). Terpengaruh: `STOK_TARGET`, `BELI_UNIT`, `SALDO_DAGANG`, persediaan, utang usaha.
2. **K-27, klaim bahan ditolak.** Diterima tunai bulan itu. Tidak ada baris tersendiri; masuk operasi karena persediaan turun sebesar klaim sedangkan utang usaha dan PPN masukan tetap atas nilai penuh. Terpengaruh: `AK_OPERASI`, `KAS`.
3. **K-22, jam orang tersedia gudang.** Tanpa faktor henti, sesuai kalimatnya. Henti gudang kosong, jadi tidak berpengaruh di masukan ini.
4. **K-31, beban menganggur gudang.** Acuan = yang lebih tinggi antara utilisasi aktivitas dan ruang; faktor serap berlaku untuk bagian tetap kesepuluh pool, termasuk SDM dan penyusutan. Hal yang sama dipakai untuk dapur dan ruang makan dengan acuannya masing-masing.
5. **K-64, nilai kini sewa.** `BAYAR_SEWA` hanya terisi di Maret karena horizon berhenti di sana; 36 pembayaran dianggap sama besar, 25 juta.
6. **K-62, akumulasi pembuka.** Diambil dari register apa adanya. Untuk `peralatan dapur sentral` (360 juta), nilainya tidak sama dengan 48 bulan × 6.875.000 = 330 juta. Tidak dikoreksi; penyusutan tetap menurut rumus K-62.
7. **K-84.** PPh 29 (9 juta, Maret) mengurangi utang PPh. Menurut rumus O.2, `AKUN:UTANG_PPH` sudah neto PPh 29, sedangkan PPh 25 tetap di akunnya sendiri.
8. **O.2, akun nol.** Semua 182 akun ditulis: 85 berisi, 97 nol. Bila mesin tidak mengeluarkan baris untuk akun nol, itu beda cakupan, bukan beda nilai.
9. **O.2, `AKUN:SALDO_LABA`.** Memuat laba berjalan dan dikurangi dividen, sehingga jumlah akun neraca nol tiap bulan. Jumlah akun laba rugi memang tidak sama dengan laba laporan, seperti dijelaskan O.2.
10. **Tanda dan pembulatan.** Akun: debit positif, kredit negatif. `kunci.csv` dibulatkan setengah menjauhi nol.

## C. Pemeriksaan sendiri

114 identitas bernilai tepat nol (daftarnya di KUNCI.md bagian 8). `tb_awal.csv` berjumlah nol; akun yang dicocokkan (kas, piutang, cadangan, persediaan, biaya dibayar di muka, utang usaha, utang lain-lain, utang THR, gaji, dan BPJS, saldo laba) sama dengan `saldo_awal.csv`. Id dan dimensi `kunci_rinci.csv` sama dengan `POS-RINCI.csv`.

## D. Yang dilewati dan yang tidak teruji

- Tidak ada pos yang dilewati.
- Tidak digerakkan oleh masukan ini: faktor skenario, rekening koran, cover melebihi kapasitas, pemenuhan gudang di bawah 100%, stok menu jadi dan barang dalam proses, shift tambahan, upah harian, tarif pool per kegiatan, valuta asing, bunga sewa (baru April), pembayaran bonus (Desember), PPN atau PPh lebih bayar, OCI, provisi, dan bulan aktual.
- Isian yang tidak dipakai karena hanya memo atau tidak bergerak: `L1.1.STATUS`, `L1.12.PLAFON`, `L1.9.TARIF_JAM_HARIAN`, `L2.E5.JAM_ORANG_HARI`, `KAP_PREP_JAM`, `KRU_PER_LINI`, `PORSI_PEMASOK`.
- Syarat skenario di kartu tidak berlaku karena masukan sudah ditetapkan.

## Revisi 11
Status: USULAN. Jenis `tb`: hanya akun TB. Kunci lama disimpan di `/home/claude/skenario_ops33/kunci/lama10/`. Masukan tidak berubah.

**Akun yang ditambah atau diubah (O.2), saldo kumulatif:**

| Akun | Januari | Februari | Maret |
|---|---|---|---|
| BIAYA_DISERAP (baru) | -315.466.280 | -625.855.207 | -964.784.293 |
| HPP lama | 1.029.219.731 | 1.977.602.122 | 3.107.004.469 |
| HPP baru | 1.035.939.731 | 1.990.247.122 | 3.127.059.469 |
| Tambahan HPP = perlengkapan meja (K-226) | 6.720.000 | 12.645.000 | 20.055.000 |

BIAYA_DISERAP = minus (upah langsung dapur K-133 + energi proses K-128 + overhead per menu K-132) ketiga menu, kumulatif. Semua komponennya sudah ada di `hitung.py`; berkas itu tidak diubah. Yang diubah hanya `tulis.py` dan `kunci_md.py`.

**Kontrol TB (sekarang assert di `tulis.py`, presisi penuh):** jumlah akun neraca = 0 tiap bulan. Jumlah akun laba rugi = minus laba bersih kumulatif + IDLE: -86.182.207; -85.467.316; -213.859.832, selisih nol. Semua akun laba rugi yang bernilai ada di `kunci.csv`.

**Bukti pos lain tetap:** perbandingan dengan salinan lama hanya menunjukkan 3 baris HPP berubah dan 3 baris BIAYA_DISERAP baru (669 menjadi 672 baris). Semua pos laporan sama; `kunci_rinci.csv` sama byte demi byte. 114 pemeriksaan tetap nol.

**Catatan:** KAPITALISASI_BIAYA dan KAPITALISASI_BUNGA ada di `AKUN-TB.csv` tetapi nol, jadi tidak diberi baris; baris nol lama untuk akun lain dibiarkan. Butir B.8 (semua 182 akun ditulis) dan kalimat terakhir B.9 (jumlah akun laba rugi tidak sama dengan laba laporan) digantikan bagian ini. K-27, K-117, dan K-217 tidak mengubah hitungan karena bloknya kosong. Tidak ada tafsiran baru yang berisiko.
