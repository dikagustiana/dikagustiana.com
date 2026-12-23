# CATATAN PENYUSUN KUNCI: OPS-27 (REKAAN)

Bahan: `KONTRAK.md`, `KEBIJAKAN.md` OPS-27, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv` (dibaca apa adanya, tidak diubah), dan contoh OPS-31 (kebijakan, catatan penyusun, `kunci.csv`, skrip `skenario_ops31/hitung.py`, `tulis.py`, `kunci_md.py`). Skrip kunci: `/home/claude/skenario_ops27/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (Fraction penuh; pembulatan hanya saat menulis).

## A. Independensi

1. Tidak ada berkas terlarang yang dibuka, dicari isinya, atau dijalankan: tidak registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `kartu/`, `specs56/`, `keluaran*`, `hasil.csv`, `SELISIH.md`, `MUTASI.csv`, `CATATAN-PAKET.md`, `skenario_ops27/tulis_masukan.py`, atau berkas lain di `skenario_ops27/` di luar `kunci/`. Di `tugas/` hanya arahan, kartu tugas, dan bagian "Untuk PENYUSUN KUNCI" dari TAMBAHAN-KUNCI-G (baris 1–21; judul bagian lain terlihat lewat grep judul).
2. `ls` hanya dijalankan pada `skenario_ops31/` (diizinkan) dan `skenario_ops27/kunci/` (folder saya, kosong saat dibuat). BP-SKEMA tidak dibaca (ada di `kerja/`).

## B. Kalimat yang ambigu atau kurang, dan tafsiran yang dipakai

1. **K-15b jam awak × unit ditangani `muat dan kirim`.** Sejak revisi 10 pembaginya unit ditangani aktivitas itu (bobot keluar 0,9 × unit terjual), jadi jam orang `muat dan kirim` = Σ(trip × jam per trip) penuh; tidak ada lagi tafsiran di butir ini (dulu 90%-nya, lihat bagian F). Terpengaruh: `JAM_ORANG`, `UTILISASI` (penentu), `FAKTOR_SERAP`, `IDLE`, `UPAH_VARIABEL`, `UPAH_PRODUK`, HPP.
2. **K-64 sewa di muka.** Nilai kini = 15 jt × anuitas di muka 24 bulan @1%; bunga Februari nol (saldo lalu nol), bunga Maret = (PV − 15 jt) × 1%. Penyusutan hak guna (PV ÷ 24) masuk pool penyusutan (PABRIK), lalu ke beban pokok lewat alokasi atau beban menganggur. Pembayaran sewa tanpa PPN.
3. **K-65 saldo pembuka biaya dibayar di muka.** Sisa masa kosong → 6 jt ÷ masa manfaat 12 = 0,5 jt/bulan; pembayaran Januari 12 jt menambah 1 jt/bulan mulai Januari.
4. **K-31 beban menganggur.** Bagian tetap kesepuluh pool (termasuk SDM tidak langsung 80%, staf gudang, penyusutan + hak guna) × (1 − faktor serap). Bagian mengikuti kegiatan pool 4–6 tidak ikut.
5. **K-29a.** Bagian bertarif = tarif × jam alat semua produk × indeks inflasi (listrik juga × skenario energi, nol). Ikut dasar PPN masukan, utang lain-lain, akrual, dan akun `GDG_*`.
6. **K-21 arus masuk** memakai unit dibeli (termasuk yang diklaim); arus retur memakai seluruh unit retur.
7. **K-55 batas BPJS.** Batas hanya Kesehatan (12 jt) dan JP (10 jt); JHT/JKK/JKM tanpa batas. Dasar UMUM (10,5 jt) kena batas JP.
8. **K-52.** Upah harian (aktivitas JAM: ambil dan kemas, muat dan kirim, retur) dan borongan (`terima` × 250) × indeks upah; masuk dasar utang gaji LANGSUNG, tidak masuk dasar BPJS/THR/bonus.
9. **K-82/K-84/K-85 saldo bertanda.** Saldo PPN dan utang PPh seluruhnya di liabilitas modal kerja (utang PPh Maret −12.293.500 tetap di liabilitas); pajak tangguhan bertanda di aset. Berbeda dari pola `max(0, …)` di skrip OPS-31; mengikuti butir † OPS-27.
10. **K-93 uang muka pelanggan.** Hanya kanal proyek dan kontraktor diisi (20 / 25 / 15 jt; pembuka 18 jt); kanal lain nol.
11. **Baris `AKUN:`.** Tanda debit positif, kredit negatif. Akun laba rugi kumulatif sejak Januari. `UTANG_PPN` = −(saldo PPN bertanda + saldo `PPN_MASUK`), `UTANG_PPH` = −(utang PPh bertanda + saldo `PPH25`) sesuai O.2. Akun yang O.2 sebut nol ditulis 0: `JUAL_KHUSUS`, `BEBAN_GARANSI`, `VARIANS_GUDANG`, `PDPT_JASA`, `HPP_JASA`, `KIRIM`, `KOMISI`, `JASA_MANAJEMEN`, `PPH_FINAL`, `SELISIH_KURS`, `DERIVATIF_LR`, sembilan `GA_*` yang tidak diisi; juga akun neraca yang pos-nya nol (`UTANG_PPH_FINAL`, `PIUTANG_TALANGAN`, `DERIVATIF`, `KAS_DIBATASI_LAIN`). Bila mesin tidak menulis akun nol, baris ini bukan selisih angka.
12. **`AKUN:IDLE`** diisi beban menganggur kumulatif (11.607.981 di Maret); ia reklasifikasi biaya yang sudah ada di akun menurut sifat, jadi dikeluarkan dari uji neraca saldo. **`AKUN:SALDO_LABA` tidak ditulis** (tidak jelas apakah memuat laba berjalan; pola OPS-31). `ELIMINASI` dan `MAP` adalah memo.
13. **K-28a.** Saldo pembuka penyisihan adalah angka masukan; beban Januari = Σ saldo akhir Januari − Σ saldo pembuka (negatif ketiga bulan, sesuai kebijakan).
14. **K-63.** Kendaraan dilepas Maret tanpa penyusutan Maret; laba = 150 − (240 − 100) = 10 jt.

## C. Pos yang dilewati

Tidak ada. Semua 41 pos POS-LAPORAN × 3 bulan dan 40 id POS-RINCI ditulis.

## D. Kecocokan dengan angka petunjuk KEBIJAKAN

Volume cepat laku × toko Januari 11.642,4; trip Januari 150 / 30 / 33,33; jam awak Januari ≈ 0,0508; penentu `muat dan kirim` tiga bulan; utilisasi ruang ≈ 0,663 / 0,658 / 0,565; faktor serap = 1 / 1 / ≈ 0,895; revolver tarik Jan dan Feb, lunasi sebagian Mar, kas akhir = 300 jt; saldo PPN positif; utang PPh Maret negatif; beban NRV negatif ketiga bulan. Semua sesuai.

## E. Tidak teruji oleh masukan ini

Valas, skenario L1.17, pembagi dijaga bernilai nol, plafon revolver mengikat, pool tanpa basis, kebutuhan beli nol, PPN lebih bayar, PPh 29, rugi fiskal, setoran modal, pencairan pinjaman, bonus dibayar, derivatif, talangan, blok K-17. `KUNCI.md` dibangkitkan dari pecahan yang sama dengan `kunci.csv`; pemeriksaan terpisah: kas metode langsung = kas tidak langsung, dan neraca saldo baris `AKUN:` berjumlah nol tiap bulan.

## F. Revisi 10

Penyusun revisi ini agen lain dari penyusun semula; yang dibaca hanya arahan mandor, `REVISI-10-KEBIJAKAN.md`, `KEBIJAKAN.md`, `POS-RINCI.csv`, masukan, berkas kunci lama, dan skrip kunci lama. Salinan kunci dan skrip lama: `/home/claude/skenario_ops27/kunci/lama9/`; pembandingnya `banding_lama9.py`. Sebelum diubah, skrip lama dijalankan ulang dan menghasilkan md5 kunci lama yang sama.

**K-nn yang diubah di hitungan.** Hanya K-15b: jam awak per unit = Σ(trip × jam per trip) ÷ Σ unit ditangani `muat dan kirim` (K-21), dihitung di bagian C sesudah K-21. K-22, K-31, K-52 tidak berubah cara hitungnya; angkanya ikut. Pemeriksaan baru: jam orang `muat dan kirim` = jam awak semua trip (tepat nol ketiga bulan). Masukan tidak berubah.

**Pos yang berubah (baru − lama, rupiah).**

| Pos | Jan | Feb | Mar |
|---|---|---|---|
| Upah harian dan borongan (bulan itu) | +2.923.200 | +2.782.710 | +2.392.551 |
| Beban kapasitas menganggur (rinci `L2.E1.IDLE`) | −1.449.254 | 0 | −9.895.316 |
| HPP (laba kotor, EBIT, EBITDA kebalikannya) | +2.923.200 | +2.782.710 | +2.392.551 |
| Beban keuangan | 0 | +30.646 | +65.495 |
| Laba sebelum pajak | −2.923.200 | −2.813.357 | −2.458.047 |
| PPh | −643.104 | −618.938 | −540.770 |
| Laba bersih | −2.280.096 | −2.194.418 | −1.917.277 |
| Utang PPh (saldo) | −643.104 | −1.262.043 | −1.802.813 |
| Utang gaji (saldo, nilai liabilitas) | +471.483 | +496.913 | +385.896 |
| Liabilitas modal kerja | −171.620 | −765.130 | −1.416.918 |
| Arus kas operasi (pendanaan kebalikannya) | −2.451.716 | −2.787.928 | −2.569.063 |
| Utang bank (rekening koran, saldo) | +2.451.716 | +5.239.644 | +7.808.708 |
| Total liabilitas (ekuitas kebalikannya) | +2.280.096 | +4.474.514 | +6.391.791 |

Total aset, kas akhir, penjualan, pengiriman, pembelian, persediaan, PPN tidak berubah. Rinci yang berubah: jam awak per unit; jam orang dan utilisasi `muat dan kirim`; `UPAH_VARIABEL`; `FAKTOR_SERAP` (0,984 / 1 / 0,806 menjadi 1 / 1 / 0,895); `IDLE`; `OVH_PRODUK` dan `UPAH_PRODUK` semua produk.

Beban menganggur turun tetapi HPP hanya bergerak sebesar upah harian, karena bagian yang tidak lagi menganggur pindah ke biaya gudang per produk dan keduanya sama-sama di beban pokok bulan itu.

**Tafsiran baru yang berisiko.** Tidak ada; contoh Januari di K-15b (0,0508) dan keadaan K-31 (1 / 1 / sekitar 0,895) cocok.
