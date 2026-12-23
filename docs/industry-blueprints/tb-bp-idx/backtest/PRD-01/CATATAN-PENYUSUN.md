# CATATAN PENYUSUN: skenario dan kunci PRD-01 (REKAAN)

Penyusun bekerja dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-01, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan contoh PRD-03 (masukan, kebijakan, kunci, skrip hitung tangan). Skrip: `/home/claude/skenario_prd01/hitung.py`, `tulis.py`, `kunci_md.py`.

## A. Pengakuan soal independensi

1. Saat mengambil BP-SKEMA §1 sampai §3, perintah potong teks yang saya pakai ikut mencetak §10, §11, dan §12 (cakupan IDX-IC, blok shift tambahan, blok tarif pool). Bagian itu di luar izin. Isinya menyebut nama baris dan fungsi (mis. bahwa jam tersedia tetap berarti shift dasar, dan pembulatan ke atas untuk shift), tetapi tidak memuat kolom rumus registry. Dua tafsiran di bawah bisa terpengaruh olehnya: butir B-1 dan B-2. Keduanya saya tandai. §3 justru tidak terbaca.
2. Tidak ada berkas `registry-*.csv`, isi `alat/`, `mesin/`, `model/`, `kartu/`, `specs56/`, folder `keluaran*`, `hasil.csv`, `banding.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `uji_*.py`, atau `bandingkan.py` yang dibuka, dicari, atau dijalankan. Tidak ada mesin hitung yang dijalankan selain skrip saya sendiri.

## B. Kalimat kebijakan yang ambigu atau kurang, dan tafsiran yang dipakai

1. **K-20 lawan K-22a, pos rinci `L2.E3.JAM_TERSEDIA`.** Label pos hanya "Jam mesin tersedia"; kebijakan punya dua besaran (shift dasar, dan termasuk shift tambahan). Dipakai: shift dasar (K-20). Terpengaruh: `JAM_TERSEDIA` Februari tahap proses utama (331,2 lawan 496,8 bila termasuk shift tambahan). Catatan: tafsiran ini sejalan dengan teks §11 yang tidak sengaja terbaca (A-1).
2. **K-22a, pembulatan shift.** "Kekurangan jam ÷ jam mesin per shift, dibulatkan ke atas" dipakai apa adanya, lalu dibatasi shift cadangan. Jam mesin per shift memakai jumlah lini, jadi satu shift tambahan berarti semua lini tahap itu. Terpengaruh: `SHIFT_AKTIF`, `BIAYA_SHIFT`, lalu upah langsung dan utang gaji Februari.
3. **K-22a, K-52, K-56: letak biaya shift.** Biaya shift dihitung sebagai bagian "upah harian dan borongan" kelompok LANGSUNG: ikut dasar utang gaji, tidak menambah dasar BPJS, THR, atau bonus, dan ikut dibagi ke produk menurut jam orang (K-33). Terpengaruh: `UPAH_PRODUK`, `BIAYA_PROD`, saldo utang gaji, arus kas operasi.
4. **K-29 dan K-30, pool SDM tidak langsung.** Tabel menyebut sifat SEMI tetapi tidak menyebut apakah porsi variabelnya diisi. Skenario mengisi `POOL_VAR_PCT` 20% untuk pool itu; bagian variabel tidak terkena faktor serap, bagian tetap terkena. Terpengaruh: `IDLE` dan `OVH_PRODUK` Maret.
5. **K-31, cakupan beban menganggur.** "Bagian tetap" ditafsirkan mencakup kesepuluh pool, termasuk SDM tidak langsung, staf pabrik, dan penyusutan pabrik (aset tetap dan hak guna). Terpengaruh: `IDLE`, `L1.15.HPP` Maret.
6. **K-23a, harga untuk NRV.** NRV memakai harga jual produk ikutan bulan terbentuk. Karena harga ampas naik di Maret, saldo awal bernilai NRV lama bercampur dengan nilai masuk NRV baru lewat rata-rata tertimbang (K-23b). Terpengaruh: `KREDIT_IKUTAN`, `HPP_IKUTAN`, `SALDO_IKUTAN` Maret.
7. **K-23b, bulan terakhir.** Target stok produk ikutan Maret memakai unit terbentuk Maret sendiri (K-03). Hal yang sama untuk bahan dan barang jadi.
8. **K-24, proses ulang dan selisih pakai.** Faktor (1 − porsi proses ulang) dikenakan ke bahan baku utama dan bahan penolong (keduanya jalur massa masuk), tidak ke kemasan. Faktor (1 + selisih pakai) dikenakan sesudah itu per bahan. Terpengaruh: `PAKAI_M`, `BELI_RP`, `SALDO_BAHAN`.
9. **K-26, refaksi.** Harga efektif = harga per kg bayar ÷ (1 − refaksi), hanya bahan baku utama. Pembelian dalam satuan tetap kg bersih yang dibutuhkan; refaksi tidak mengubah kuantitas. Terpengaruh: `BELI_RP`, utang usaha, PPN masukan.
10. **K-28, sel energi lain.** Kebijakan mengizinkan `L2.E3.ENERGI_UNIT` diisi langsung untuk sel yang tidak diisi lapis khusus. Skenario mengisi listrik di tahap kemas untuk kedua produk. Anggapan: pengisian langsung dan pengisian lewat lapis khusus bisa hidup berdampingan pada baris yang sama selama selnya berbeda. Anggapan yang sama dipakai untuk `JAM_MESIN_UNIT` (pengeringan, kemas), `RESEP_MASUK` (bahan penolong), dan `HARGA_LOKAL` (bahan penolong, kemasan). Terpengaruh: `ENERGI`, `JAM_MESIN`, `PAKAI_M`, `BELI_RP`.
11. **K-20, input pembanding.** `KAP_JAM`, `ORANG_PER_LINI`, dan `HC_HARIAN` dikosongkan karena kebijakan menyebutnya tidak memengaruhi laporan. Bila mesin membagi dengan salah satunya, bisa muncul galat atau cek kapasitas yang tidak bermakna.
12. **K-34, dasar WIP.** Saldo WIP dihitung dari biaya produksi sesudah dikurangi kredit produk ikutan. Terpengaruh: `SALDO_WIP`.
13. **K-15 dan K-66.** Beban olah dan jual produk ikutan masuk dasar PPN masukan dan utang lain-lain, tetapi tidak masuk dasar akrual, karena K-66 hanya menyebut beban umum tunai, overhead pabrik tunai, dan energi proses. Terpengaruh: saldo akrual.
14. **K-29a dan K-66.** Bagian mengikuti kegiatan pool listrik dan pemeliharaan mesin ikut dasar akrual, dasar PPN masukan, dan utang lain-lain (sesuai kalimat "jumlah inilah yang dibayar").
15. **K-52, borongan.** Unit keluar tahap berbasis BORONG = unit masuk tahap × rendemen tahap; untuk tahap kemas sama dengan volume produksi.
16. **Akun TB laba rugi di `kunci.csv`.** KONTRAK butir 9 menyebut akun laba rugi = saldo awal + jumlah arus, jadi baris `AKUN:` laba rugi saya isi kumulatif sejak Januari, debit positif. Pemetaan yang saya anggap: `PENJUALAN` = pendapatan kotor produk utama (kredit); `POTONGAN`, `KLAIM`, `RETUR` = pengurangnya (debit); `PDPT_SAMPINGAN` = penjualan produk ikutan; `HPP` = beban pokok produk utama saja; `IDLE`, `AFKIR`, `HPP_IKUTAN` terpisah. Kebijakan tidak menyebut akun mana menampung apa. Bila mesin membukukan biaya produksi menurut sifat (gaji, energi, overhead) lalu memindahkannya, saldo akun `HPP` bisa berbeda cara saji walau laba ruginya sama. Selisih pada baris-baris ini perlu dibaca sebagai beda penyajian lebih dulu.
17. **Akun PPN dan PPh.** Mengikuti pola PRD-03: `UTANG_PPN` = saldo awal + PPN keluaran kumulatif − setoran kumulatif (kredit), `PPN_MASUK` = PPN masukan kumulatif (debit), `UTANG_PPH` = beban pajak kini kumulatif (kredit), `PPH25` = angsuran kumulatif (debit).
18. **Saldo pembuka aset tetap.** Diisi dua kali seperti PRD-03: di `isian.csv` (`L1.11.HARGA_AWAL`, `L1.11.AKUM_AWAL`) dan di `saldo_awal.csv` (`L1.11.HARGA`, `L1.11.AKUM`).
19. **Basis upah.** Ditulis dua kali seperti PRD-03: atribut di `anggota.csv` dan baris `L2.E3.BASIS_UPAH` di `isian.csv`.
20. **K-90, piutang pembuka.** Saldo pembuka piutang dan utang tidak diturunkan dari rumus hari; ia angka rekaan. Perubahan Januari dihitung dari saldo pembuka itu (K-02).

## C. Belum selesai atau tidak teruji oleh skenario ini

1. Batas shift cadangan tidak pernah mengikat: kebutuhan Februari 1 shift, cadangan 1. Rumus `min` dan pembulatan ke atas teruji (0,17 menjadi 1), tetapi kasus kebutuhan melebihi cadangan tidak.
2. Shift tambahan hanya terbuka di proses utama pada Februari. Pengeringan punya cadangan tetapi tidak pernah kekurangan jam.
3. Tahap penentu selalu proses utama. Pergantian tahap penentu antarbulan tidak teruji.
4. Rekening koran tidak pernah menyentuh plafon.
5. Lapis umum mengikuti cakupan PRD-03. Tidak teruji: provisi, pengukuran kembali imbalan kerja dan OCI, pajak tangguhan, uang muka pelanggan dan pemasok, valas, biaya bersama entitas, input skenario L1.17, rugi fiskal awal, PPh 29.
6. Harga USD dan kurs kosong. Refaksi hanya pada bahan baku utama.
7. Kunci hanya tiga bulan. Tidak ada bulan AKTUAL, jadi varians produksi dan pembanding aktual lapis khusus tidak teruji.
8. Pos analisis per kg (bagian O kebijakan) tidak masuk kunci.
9. `KUNCI.md` dibangkitkan skrip dari hitungan pecahan yang sama dengan `kunci.csv`. Ia memperlihatkan aritmetikanya, tetapi bukan hitungan kedua yang terpisah. Pemeriksaan silang yang benar-benar terpisah hanya identitas di bagian 7 `KUNCI.md` (neraca, kas metode langsung, neraca massa, kredit lawan nilai masuk persediaan ikutan, alokasi habis).

## Revisi 11

Jenis paket `tb`: angka laporan dan pos rinci tidak berubah. Dikerjakan penyusun lanjutan dari skrip pendahulu (`skenario_prd01/`); salinan lama ada di `lama10/` di folder itu.

1. **Akun yang ditambah: `AKUN:BIAYA_DISERAP`** (bagian O, K-34). Dihitung dari komponen yang sudah ada di `hitung.py`: upah langsung (K-33) + energi proses (K-28) + overhead per produk, yaitu alokasi pool dan bagian mengikuti kegiatan (K-32, K-29a), semua produk, kumulatif sejak Januari, tanda negatif.

| Bulan | Saldo kumulatif di `kunci.csv` |
|---|---|
| 2027-01 | -238.537.526 |
| 2027-02 | -510.907.884 |
| 2027-03 | -728.032.210 |

2. **`K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN`** nol di ketiga bulan (blok kosong, K-17) dan tidak ditulis di `kunci.csv`.
3. **Kontrol, semua tepat nol dalam pecahan penuh, tiap bulan:** biaya konversi per produk = SDM LANGSUNG + sepuluh pool (dasar dan mengikuti kegiatan) + energi proses − kapasitas menganggur; jumlah akun neraca termasuk SALDO_LABA = 0; jumlah akun laba rugi = − laba bersih kumulatif + saldo IDLE. Saldo IDLE: 0 / 0 / 13.054.781. Akun laba rugi yang TIDAK ditulis di `kunci.csv` (tetap seperti kunci lama, tetapi dihitung untuk kontrol di `hitung.py`): semua akun biaya menurut sifat (gaji, upah, THR, bonus, BPJS, imbalan, penyusutan, energi, overhead), beban penjualan dan umum, bunga, lain-lain, pajak.
4. **Bukti baris lama tidak berubah:** 231 baris lama `kunci.csv` sama persis dengan salinan lama; yang bertambah hanya 3 baris BIAYA_DISERAP. `kunci_rinci.csv` hasil jalan ulang sama byte demi byte dengan yang lama. `KUNCI.md` hanya bertambah (bagian akun BIAYA_DISERAP), tidak ada baris yang berganti.
5. **Tafsiran.** `SALDO_LABA` tidak ditulis sebagai baris kunci, seperti kunci lama; saldonya (sesudah laba berjalan dan dividen) dihitung di skrip untuk kontrol neraca. Tidak ada tafsiran baru yang berisiko.
6. `tulis.py` paket ini juga menulis `masukan/`. Ia dijalankan ke folder sementara; berkas masukan yang dihasilkannya sama byte demi byte dengan `masukan/` paket, dan folder paket tidak ditulis.
