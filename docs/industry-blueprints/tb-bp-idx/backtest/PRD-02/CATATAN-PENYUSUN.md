# CATATAN PENYUSUN KUNCI: PRD-02 (REKAAN)

Penyusun kunci bekerja dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-02, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah; md5 sebelum dan sesudah sama), serta pola PRD-01 (`KEBIJAKAN.md`, `kunci.csv`, `kunci_rinci.csv`, `CATATAN-PENYUSUN.md`, `skenario_prd01/hitung.py`, `tulis.py`, `kunci_md.py`). Skrip: `/home/claude/skenario_prd02/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Skrip membaca masukan langsung dari CSV; tidak ada angka input yang diketik ulang.

## A. Pengakuan soal independensi

1. Tidak ada berkas terlarang yang dibuka, dicari isinya, atau dijalankan: tidak ada `registry-*.csv`, isi `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `kartu/`, `specs56/`, folder `keluaran*`, `hasil.csv`, `banding*.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `CATATAN-PAKET.md`, `uji_*.py`, `bandingkan.py`, `banding_rinci.py`. Tidak ada mesin hitung yang dijalankan.
2. Satu hal yang perlu dicatat: sebelum membuat folder `kunci/`, saya menjalankan `ls /home/claude/skenario_prd02/` untuk memeriksa apakah folder itu ada. Hasilnya memperlihatkan nama berkas `tulis_masukan.py`. Isinya tidak dibuka. Saya juga menjalankan `wc -l` pada `PRD-02/*.csv` dan `PRD-02/masukan/*.csv` (hanya berkas yang diizinkan).

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **`L2.E3.JAM_TERSEDIA` (K-20 lawan K-22a).** Label pos hanya "Jam mesin tersedia". Dipakai jam shift dasar (K-20), seperti PRD-01. Terpengaruh: pemasakan Maret 382,72 (bila termasuk shift tambahan: 574,08).
2. **`L2.E3.UPAH_VARIABEL` (K-52).** Label "Upah harian dan borongan". K-52 menyebut jumlahnya "ditambah biaya shift tambahan", jadi biaya shift ikut. Terpengaruh: Maret 60.313.442 (tanpa shift: 37.213.442).
3. **`L3.PRD02.KEMASAN_KG` (K-112).** Diisi resep per kg = kemasan per pak ÷ (berat ÷ 1.000), **tanpa** penyimpangan takaran (2; 2,5; 1).
4. **`L3.PRD02.HARGA_JUAL` (K-14, K-111).** Harga bersih per kg = neto produk di semua kanal ÷ volume jual (sebelum retur), lalu × berat ÷ 1.000.
5. **`L3.PRD02.BIAYA_UNIT`.** Biaya rata-rata per kg barang jadi (K-35, sesudah biaya selesai bulan itu) × berat ÷ 1.000.
6. **Karton per pak (`KARTON_PAK` 0,041666666667 dan 0,083333333333).** Dipakai persis desimal di masukan, bukan 1/24 dan 1/12. Efeknya di bawah satu rupiah per bulan.
7. **Rendemen dan produk ikutan (K-21, K-23a).** Kg masuk tahap s = produksi ÷ hasil kali rendemen dari s sampai pengemasan. Trimming = kg masuk penggilingan × porsi; turun kelas = kg masuk pengemasan × koefisien. Produk ikutan tidak mengubah rantai massa.
8. **Bahan (K-24).** Rework bentuk hanya memotong protein (jalur massa masuk); penyimpangan takaran dikalikan sesudah kedua jalur dijumlahkan, untuk semua bahan.
9. **Energi (K-28).** Empat pasangan: gas di pemasakan, listrik pembekuan di pembekuan (lapis khusus), listrik pembekuan di pengemasan, uap di pemasakan hanya siap saji (sel engine). Semuanya dari kg **masuk** tahap.
10. **Shift tambahan (K-22a).** Maret pemasakan kurang 23,8 jam; satu shift = 26 × 8 × 1 × 0,92 = 191,36 jam; pembulatan ke atas 0,12 → 1 (dibatasi cadangan 1). Biaya 22 jt × 1,05 = 23,1 jt masuk upah langsung, dasar utang gaji, bukan dasar BPJS/THR/bonus. Pembekuan Maret utilisasi 0,955, tidak membuka shift.
11. **Faktor serap (K-31).** Utilisasi penentu memakai jam shift dasar, tidak terpengaruh shift tambahan. Januari 0,942 (beban menganggur 8.226.174); Februari dan Maret 1.
12. **Basis pool mutu dan sanitasi** = volume produksi (kg barang jadi) per produk; pemeliharaan bangunan = luas.
13. **Beban olah dan jual produk ikutan (K-15, K-66).** Masuk dasar PPN masukan dan utang lain-lain, tetapi **tidak** masuk dasar akrual (K-66 hanya menyebut beban umum tunai, overhead pool 4–10 termasuk bagian bertarif, dan energi proses).
14. **Biaya dibayar di muka (K-65†).** Sisa masa saldo pembuka kosong → masa manfaat 12. Cicilan saldo pembuka 12 jt ÷ 12 = 1 jt per bulan, ditambah 24 jt ÷ 12 = 2 jt mulai Januari.
15. **Register aset (K-60, K-62).** Akumulasi pembuka diambil dari register, walaupun tidak sama dengan tanggal perolehan × penyusutan bulanan (lini produksi: 900 jt = 45 bulan, padahal 2022-04 s.d. 2026-12 = 57 bulan; kendaraan: 210 jt = 44,8 bulan, padahal 48 bulan). Penyusutan bulanan tetap (harga − sisa) ÷ umur dan berjalan karena umur belum habis menurut tanggal. Pelepasan kendaraan Maret memakai akumulasi akhir Februari 219.375.000 → rugi 20.625.000. Bila mesin menghitung ulang akumulasi dari tanggal, rugi pelepasan dan saldo `AKUM` akan berbeda.
16. **Saldo PPN dan utang PPh bertanda (K-82†, K-84†, K-96†).** Februari PPN lebih bayar −21.678.020 dan utang PPh −11.856.029 tetap di liabilitas modal kerja sebagai angka negatif; aset modal kerja tidak memuatnya. Setoran Maret nol karena saldo Februari negatif.
17. **Akun TB di `kunci.csv`.** Mengikuti pola PRD-01 (36 akun): akun laba rugi kumulatif sejak Januari, debit positif. `UTANG_PPN` = saldo awal + PPN keluaran kumulatif − setoran kumulatif; `PPN_MASUK` = PPN masukan kumulatif; `UTANG_PPH` = beban pajak kini kumulatif; `PPH25` = angsuran kumulatif; `HPP` = beban pokok produk utama saja (`IDLE`, `AFKIR`, `HPP_IKUTAN` terpisah); `PENJUALAN` = kotor produk utama, `POTONGAN`/`KLAIM`/`RETUR` pengurangnya, `PDPT_SAMPINGAN` = penjualan produk ikutan. Selisih pada baris ini dibaca sebagai beda penyajian lebih dulu.
18. **Siap saji beku di distributor beku.** Tidak ada volume dan harga; pos `PDPT_NETO` kombinasi itu ditulis 0.
19. **Saldo pembuka piutang, utang, THR.** Angka masukan apa adanya; perubahan Januari dihitung dari saldo itu (K-02).

## C. Syarat P

Bagian P PRD-02 tidak memuat syarat skenario (masukan sudah ditetapkan). Semua pembagi yang "tidak dijaga tetapi tidak nol" memang tidak nol pada masukan ini (jam orang total, kapasitas normal 0,82, hari kalender, rendemen).

## D. Pos yang dilewati, belum selesai, atau tidak teruji

1. Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati.
2. Batas shift cadangan tidak pernah mengikat (kebutuhan 1, cadangan 1); shift pembekuan tidak pernah terbuka; tahap penentu selalu pemasakan.
3. Tidak teruji oleh masukan: provisi, OCI pengukuran kembali, pajak tangguhan, uang muka, valas dan harga USD, biaya bersama entitas, skenario L1.17, rugi fiskal awal, PPh 29, pencairan pinjaman, setoran modal, tarif borongan per produk, alokasi pool dengan basis nol, bulan AKTUAL dan varians. Kode untuk beberapa cabang ini ada di `hitung.py` tetapi bernilai nol.
4. Rekening koran tidak menyentuh plafon (tarik Maret 473,4 jt dari plafon 800 jt).
5. `KUNCI.md` dibangkitkan dari hitungan pecahan yang sama dengan `kunci.csv`; pemeriksaan silang yang terpisah hanya identitas (neraca, kas metode langsung, neraca massa, mutasi persediaan, kredit ikutan lawan nilai masuk, alokasi habis): 131 butir, semua nol.

## Revisi 11

Jenis paket `tb`: angka laporan dan pos rinci tidak berubah. Dikerjakan penyusun lanjutan dari skrip pendahulu (`skenario_prd02/kunci/`); salinan lama ada di `lama10/` di folder itu.

1. **Akun yang ditambah: `AKUN:BIAYA_DISERAP`** (bagian O, K-34). Dihitung dari komponen yang sudah ada di `hitung.py`: upah langsung (K-33) + energi proses (K-28) + overhead per produk, yaitu alokasi pool dan bagian mengikuti kegiatan (K-32, K-29a), semua produk, kumulatif sejak Januari, tanda negatif.

| Bulan | Saldo kumulatif di `kunci.csv` |
|---|---|
| 2027-01 | -418.664.064 |
| 2027-02 | -885.634.898 |
| 2027-03 | -1.401.595.253 |

2. **`K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN`** nol di ketiga bulan (blok kosong, K-17) dan tidak ditulis di `kunci.csv`.
3. **Kontrol, semua tepat nol dalam pecahan penuh, tiap bulan:** biaya konversi per produk = SDM LANGSUNG + sepuluh pool (dasar dan mengikuti kegiatan) + energi proses − kapasitas menganggur; jumlah akun neraca termasuk SALDO_LABA = 0; jumlah akun laba rugi = − laba bersih kumulatif + saldo IDLE. Saldo IDLE: 8.226.174 / 8.226.174 / 8.226.174. Akun laba rugi yang TIDAK ditulis di `kunci.csv` (tetap seperti kunci lama, tetapi dihitung untuk kontrol di `hitung.py`): semua akun biaya menurut sifat (gaji, upah, THR, bonus, BPJS, imbalan, penyusutan, energi, overhead), beban penjualan dan umum, bunga, lain-lain, pajak.
4. **Bukti baris lama tidak berubah:** 231 baris lama `kunci.csv` sama persis dengan salinan lama; yang bertambah hanya 3 baris BIAYA_DISERAP. `kunci_rinci.csv` hasil jalan ulang sama byte demi byte dengan yang lama. `KUNCI.md` hanya bertambah (bagian akun BIAYA_DISERAP), tidak ada baris yang berganti.
5. **Tafsiran.** `SALDO_LABA` tidak ditulis sebagai baris kunci, seperti kunci lama; saldonya (sesudah laba berjalan dan dividen) dihitung di skrip untuk kontrol neraca. Tidak ada tafsiran baru yang berisiko.
