# CATATAN PENYUSUN KUNCI: OPS-32 (REKAAN)

Bahan: `arahan9-kunci.md`, kartu `kunci-OPS-32.md`, bagian "Untuk PENYUSUN KUNCI" di `TAMBAHAN-KUNCI-G.md`, `KONTRAK.md`, `KEBIJAKAN.md` OPS-32, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv` (dibaca saja, tidak diubah), serta contoh OPS-31 (`KEBIJAKAN.md`, `CATATAN-PENYUSUN.md`, `kunci.csv`, `skenario_ops31/hitung.py`, `tulis.py`, `kunci_md.py`). Skrip: `/home/claude/skenario_ops32/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Skrip membaca angka langsung dari `masukan/`, tidak menyalin angka dengan tangan.

## A. Independensi

1. Tidak ada berkas terlarang yang dibuka, dibaca, dicari, atau dijalankan: tidak registry, `paket/`, `paket-lama/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/` (termasuk BP-SKEMA), `kartu/`, `specs56/`, `keluaran*`, `hasil.csv`, `SELISIH.md`, `MUTASI.csv`, `CATATAN-PAKET.md`, `skenario_ops32/tulis_masukan.py`, atau berkas lain di `skenario_ops32/` di luar folder `kunci/` milik saya. Tidak ada `ls` pada folder paket atau `skenario_ops32/`. Di `tugas/` hanya arahan, kartu saya, dan bagian penyusun kunci di TAMBAHAN (lewat `grep` judul lalu baca baris 15–21).
2. BP-SKEMA §1–§3 tidak dibaca (di `kerja/`). Semua tafsiran berasal dari KEBIJAKAN.

## B. Tafsiran (kalimat kurang jelas) dan pos terpengaruh

1. **Tanda `AKUN:`** debit positif, kredit negatif, sama dengan `tb_awal.csv` dan kunci OPS-31.
2. **`AKUN:SALDO_LABA` tidak ditulis.** O.2 menyebut "akun neraca lain = saldo neraca pos itu", tetapi akun laba rugi TB juga kumulatif, sehingga saldo laba TB bisa berarti saldo pembuka − dividen (tanpa laba berjalan) atau saldo neraca. Mengikuti OPS-31 yang cocok penuh: dilewati. Pos `L1.13.SALDO_LABA` tetap ada. Akun memo `ELIMINASI` dan `MAP` juga tidak ditulis.
3. **`AKUN:IDLE`** = beban menganggur kumulatif (0; 0; 6.862.241). Ia reklasifikasi dari akun sifat (GAJI, PENY, GDG_*), jadi uji neraca saldo mengecualikannya (sama dengan OPS-31).
4. **Akun bernilai nol ditulis** bila O.2 menyebutnya (KIRIM, KOMISI, LISTING, VARIANS_GUDANG, JASA_MANAJEMEN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, sembilan GA lain) serta akun neraca nol yang jelas dari kebijakan (PIUTANG_TALANGAN, DERIVATIF, KAS_DIBATASI_LAIN, UTANG_PPH_FINAL). Bila mesin tidak menulisnya, baris ini hanya beda kelengkapan.
5. **`UTANG_PPN` dan `UTANG_PPH`** persis rumus O.2: −(saldo bertanda + saldo `PPN_MASUK`/`PPH25` kumulatif).
6. **K-28a price protection "bulan itu"** dipakai juga untuk pembagi harga perolehan bulan itu: ponsel Januari 0 (penurunan kosong), Februari (200.000 − 150.000) ÷ 2.405.000, Maret 200.000 ÷ 2.405.000; komputer 400.000 ÷ 6.115.000 tiap bulan. Terpengaruh: `PENYISIHAN_SALDO`, `NRV_MODEL_LAMA`, `BEBAN_NRV`, HPP, persediaan neto.
7. **K-64 sewa.** Liabilitas awal = 25 juta × anuitas di muka 24 bulan pada 1% per bulan; bunga bulan mulai nol; pembayaran Februari dan Maret 25 juta. Terpengaruh: `BUNGA_SEWA`, `PENY_ROU`, liabilitas sewa, pendanaan.
8. **K-18/K-50 teknisi** pecahan (4,694; 4,905; 4,333) ditambahkan ke 66 orang JUAL apa adanya; ikut gaji, THR, bonus, BPJS (batas per orang), dan utang gaji/BPJS JUAL. THR dan bonus diakru dengan jumlah orang bulan itu; saldo pembuka utang THR diambil dari `saldo_awal.csv`.
9. **K-22 jam orang tersedia** tanpa faktor henti; jam alat tersedia dengan faktor henti. Rasio jam alat `retur` nol.
10. **K-29a bagian bertarif** dialokasikan per jam alat produk tanpa faktor serap; masuk akrual, dasar PPN masukan, utang lain-lain, dan akun `GDG_*`. Pool tanpa basis tidak ada.
11. **K-52 dan K-56.** Upah harian (aktivitas JAM) dan borongan (`terima`) masuk dasar utang gaji LANGSUNG, tidak menambah dasar BPJS, THR, bonus.
12. **K-82/K-84/K-95/K-96.** Saldo PPN dan utang PPh bertanda seluruhnya di liabilitas modal kerja (keduanya positif di ketiga bulan, jadi tafsiran ini tidak mengubah angka).
13. **K-14a jasa** dianggap diterima tunai termasuk PPN 11% (uji kas metode langsung memakai ini; tidak mengubah angka laporan).
14. **K-65** saldo pembuka prepaid 6 juta ÷ 12 karena sisa masa kosong; pembayaran Januari 12 juta ÷ 12.
15. **K-103** arus kas operasi dikurangi pengukuran kembali 6 juta di Maret; uji kas metode langsung cocok.

## C. Pos yang dilewati / belum selesai

- Tidak ada pos `POS-LAPORAN.csv` atau `POS-RINCI.csv` yang dilewati: 41 pos × 3 bulan dan 40 id rinci lengkap (606 baris).
- Dilewati di baris `AKUN:`: `SALDO_LABA`, `ELIMINASI`, `MAP` (lihat B.2).
- Syarat P: karena masukan sudah ditetapkan, yang dapat saya periksa hanya pembagi. Semua pembagi dijaga dan tidak dijaga yang disebut P(b) tidak nol pada masukan ini. Angka penunjuk di KEBIJAKAN (teknisi ≈ 4,69/4,90/4,33; utilisasi penentu ≈ 0,867/0,981/0,800; utilisasi ruang ≈ 0,446/0,451/0,393; faktor serap Maret ≈ 0,941, menganggur ≈ 6,86 juta; NRV Januari negatif; CKPN Maret negatif; kas di atas minimum) semuanya terpenuhi oleh hitungan saya.

## D. Pemeriksaan sendiri (semua nol persis dalam pecahan)

Neraca pembuka seimbang dan `tb_awal` nol; aset = liabilitas + ekuitas tiap bulan (12.934.843.910; 17.379.975.262; 13.110.933.445); kas akhir = kas awal + arus kas bersih (2.628.731.851; 5.526.111.605; 3.362.344.905) dan sama dengan kas metode langsung; mutasi unit dan Rp tiap produk menutup; target stok tercapai; pool = alokasi + menganggur; bagian bertarif habis teralokasi; upah langsung habis teralokasi; mutasi aset tetap menutup; neraca saldo dari baris `AKUN:` (tanpa IDLE) + saldo laba pembuka − dividen = nol tiap bulan.
