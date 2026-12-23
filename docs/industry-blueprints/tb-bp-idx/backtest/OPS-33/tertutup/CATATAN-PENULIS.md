# CATATAN PENULIS KEBIJAKAN: OPS-33 (engine E1 + E2 + E5)

Status: usulan. Ditulis dari kolom `rumus` registry paket, `masukan/` (dibaca, tidak diubah), dan `CATATAN-PAKET.md`. Mesin hitung **tidak dijalankan**.

`cmp`: registry L1, L2-E1, L2-E2, dan L2-E5 paket ini identik dengan OPS-32/36 (E1), PRD-03/47 (E2), OPS-43/55 (E5). Hanya L2-IF dan L3 yang khusus. Paragraf lapis umum yang sama kata demi kata diambil `bangun_kebijakan.py` dari PRD-47 (penanda di `bagian_AE.md`, `bagian_FP.md`); sisanya ditulis untuk paket ini.

Pemeriksaan sendiri: `hitung_tangan.py` (Fraction, dari kalimat KEBIJAKAN + masukan, tanpa membaca registry) lawan keluaran yang sudah dibuat mandor di `/tmp/s7/f/OPS-33`, toleransi 0,01 rupiah atau relatif 1e-12:
- pos laporan 123 dari 123; akun TB 540 dari 540 (180 akun × 3 bulan, termasuk yang nol); pos rinci 336 dari 336 sel (39 pos); semua sel antara 1.167 dari 1.167. Tidak ada selisih yang perlu dijelaskan.
- `periksa_penulis.py`: semua id Input dan Saldo awal ada di daftar, semua input engine dan lapis khusus disebut, tanpa sisa penanda, semua rujukan K-nn terdefinisi. ("GARIS_LURUS" yang dilaporkannya adalah bagian id input L2.E5.PORSI_GARIS_LURUS, bukan fungsi rumus.)

## 0. Beda dengan kartu penugasan

Penugasan menyebut SERAH/TERIMA antar-engine di paket ini bernilai nol karena satuan engine tidak sama. Itu **tidak cocok** dengan registry dan keluaran paket ini: tidak ada baris SERAH/TERIMA di `paket/`, satuan gudang dan dapur sama (kg), dan penjualan internal gudang **tidak nol** (322,1 / 287,8 / 349,6 juta, `L2.IF.PDPT_INTERNAL`). Yang bernilai nol hanya dua cek memo (`CEK_TRANSFER_RP`, `CEK_BAHAN_KELUAR_MASUK`) karena kedua sisi sama. Kebijakan (K-241 sampai K-243, K-247) menggambarkan keadaan sebenarnya.

## 1. Keraguan atas rumus (lima terpenting di atas)

1. **Pemenuhan gudang di bawah 100% tidak mengurangi pembelian dapur (K-10).** `L2.E1.VOL_JUAL` = pesanan × pemenuhan, tetapi `L2.E2.BELI_UNIT` tidak membaca pemenuhan. Bila diisi mis. 95%, dapur tetap menerima 100% bahan pada harga transfer; 5% yang tidak dikirim gudang tidak ikut tereliminasi, sehingga tampil sebagai pembelian luar (utang usaha, PPN masukan) pada harga transfer. Hanya cek memo yang menandainya. Di masukan ini 100%, jadi tidak berdampak.
2. **Food cost aktual (memo) tidak sebanding dengan food cost teoretis (O.3).** `FOOD_COST_AKTUAL` hanya memuat beban pokok, waste, dan bahan dibuang di gudang, jadi mengikuti kiriman (bukan pemakaian) dan tanpa susu dan minuman dasar dan kemasan; `FOOD_COST_TEORETIS` memuat kelima bahan. Selisihnya negatif 48,0 / 42,5 / 66,7 juta, padahal seharusnya menunjukkan waste dan porsi berlebih (positif). Prime cost, food cost per transaksi, dan cek food cost ikut terpengaruh. Hanya memo.
3. **Klaim bahan ditolak (K-27).** Kg ditolak tetap masuk pembelian bruto (utang usaha dan PPN masukan), sedangkan klaimnya mengurangi persediaan dan, karena hari tagih kosong, dianggap diterima tunai. PPN masukan dan utang usaha lebih tinggi daripada barang yang diterima (klaim sekitar 2,1 / 1,9 / 2,1 juta per bulan). Catatan registry `HARGA_BELI_KG` menyebut harga "bersih dari bahan ditolak", yang bertentangan dengan pengurangan klaim terpisah.
4. **Penyusutan sewa outlet kedua (K-64, K-245).** Tujuan PABRIK membuat 21,4 juta penyusutan Maret masuk biaya menu, gudang, dan ruang makan outlet pertama walaupun outlet kedua belum berjualan. Memo `BEBAN_SEWA` membaca tujuan JUAL saja, jadi rasio hunian tidak memuat sewa itu dan malah berisi penyusutan kendaraan.
5. **Piutang delivery bruto dan komisi platform terpisah (K-90, K-118).** Platform biasanya menyetor neto. Model mencatat piutang 7 hari atas nilai sebelum komisi dan komisi sebagai utang 30 hari, ditambah PPN masukan 0,9 atas komisi. Laba tidak berubah, kas dan modal kerja berubah.
6. Resep tidak dibedakan per saluran, jadi kemasan terpakai penuh untuk porsi dine-in; kemasan juga ikut naik karena susut persiapan (K-124, K-125).
7. Void (K-113) hanya mengurangi pendapatan; porsi tetap diproduksi. Unit retur dapur tidak kembali ke stok.
8. Kapasitas kursi adalah kapasitas sebulan penuh jam buka; jam ramai tidak dimodelkan, sehingga cover tidak pernah terbatas.
9. Utilisasi dapur hanya dari jam alat, sedangkan gudang memakai yang terbesar dari jam alat, unit, dan jam orang. Kekurangan kru dapur tidak menaikkan faktor serap.
10. Memo `BIAYA_PER_KG_PREP` membagi dengan porsi, bukan kg.

## 2. Celah registry baru

- Butir 1.1 (pemenuhan tidak mengalir ke dapur) dan 1.2 (cakupan food cost aktual) belum tercatat di CATATAN-PAKET sebagai celah.
- Bagian "Celah registry" di CATATAN-PAKET sudah usang untuk butir 1 dan 2: registry sekarang membagi porsi dine-in dengan faktor skenario volume, dan biaya resep memakai harga bahan dapur (bahan BELI ikut dinilai). Butir 3 (bahan INTERNAL tanpa peta berharga nol) dan 4 (gudang tanpa kegiatan membagi nol) masih berlaku. Catatan DIMENSI lapis khusus menyebut lima bahan gudang; masukan memakai tiga.
- Pembagi tanpa penjaga: lihat KEBIJAKAN bagian P(b).

## 3. Kebijakan lapis umum yang disesuaikan (†)

K-01, K-05, K-06, K-07, K-08, K-09, K-40, K-41, K-43, K-44, K-45, K-50, K-52, K-55, K-56, K-58, K-61, K-62, K-64, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-92, K-94, K-95, K-96, K-100, K-102, K-103. K-82, K-84, K-85, K-95, K-96, K-102 memakai saldo bertanda sesuai rumus L1 (kerangka penyiap memuat kalimat lama).

## 4. Mutasi (`MUTASI.csv`, 23 baris)

`buat_mutasi.py` memeriksa `lama` ada tepat sekali di rumus baris `id` dan rumus hasil terbaca parser. `bukti_mutasi.py` meniru tiap mutasi di `hitung_tangan.py` dan menghitung sel yang berubah lebih dari 1 rupiah (rinci bukan rupiah: relatif 1e-6). Belum diuji dengan mesin.

| Mutasi | Pos laporan | Akun TB | Pos rinci |
|---|---|---|---|
| target stok gudang tanpa par level | 65 | 41 | 132 |
| pembelian gudang tidak menutup bahan dibuang | 65 | 39 | 62 |
| klaim bahan ditolak bernilai nol | 57 | 30 | 54 |
| harga jual transfer memakai harga beli gudang | 62 | 23 | 12 |
| harga bahan dapur memakai harga beli gudang | 65 | 26 | 36 |
| kiriman gudang mengikuti pemakaian dapur | 65 | 40 | 143 |
| upah langsung gudang tanpa porsi bersama | 55 | 13 | 9 |
| pemakaian dapur tanpa porsi berlebih | 65 | 41 | 112 |
| energi dapur dari porsi masuk stasiun | 65 | 29 | 12 |
| penyusutan hak guna tidak masuk pool dapur | 18 | 6 | 7 |
| upah langsung dapur tanpa porsi bersama | 54 | 15 | 18 |
| komisi platform dari pendapatan bruto | 62 | 23 | 3 |
| putaran kursi tanpa jam duduk | **0** | 3 | 27 |
| kursi tutup tidak mengurangi kapasitas | **0** | 2 | 8 |
| hari tutup tidak mengurangi kapasitas | **0** | **0** | 3 |
| faktor serap ruang makan tanpa batas 1 | **0** | 1 | 6 |
| upah ruang makan menurut jam alat | **0** | **0** | 12 |
| upah ruang makan tanpa porsi bersama | 54 | 12 | 12 |
| energi ruang makan tanpa indeks inflasi | 65 | 26 | 12 |
| penjualan internal tidak dieliminasi dari beban pokok | 55 | 13 | 0 |
| utang usaha tanpa eliminasi | 18 | 6 | 0 |
| PPN masukan tanpa eliminasi | 26 | 8 | 0 |
| biaya layanan ruang makan tidak masuk pendapatan | 54 | 12 | 0 |

Lima mutasi bertanda **0** hanya memindahkan biaya antara zona dan beban menganggur di beban pokok bulan yang sama, jadi hanya tertangkap akun IDLE atau kunci rinci. Dua di antaranya (`hari tutup`, `upah ruang makan menurut jam alat`) **hanya** tertangkap kunci rinci. `uji_mutasi_kunci.py` membaca `MUTASI.csv` di folder paket; mandor perlu menyalinnya dari `tertutup/`.

## 5. Cabang tak teruji oleh masukan ini

- Gudang: pemenuhan < 100%; pembelian dibatasi nol; faktor serap dibatasi 1; utilisasi ruang di atas utilisasi aktivitas; tarif pool; upah harian dan borongan; retur, diskon, promo; pengiriman; prinsipal (rabat, insentif, kompensasi, piutang klaim); penyisihan; pembiayaan persediaan; harga USD, bea, biaya proses.
- Dapur: shift tambahan; upah harian dan borongan (ketiga bagian upah langsung runtuh menjadi sisa saja); tarif pool; faktor serap dibatasi 1; stok menu jadi, penghapusan, barang dalam proses; susut di lebih dari satu stasiun; rute stasiun; basis pakai bahan; klaim; semua blok K-117.
- Ruang makan: permintaan melebihi kapasitas (tamu ditolak) dan pembagian antarkanal; minimum tagihan; diskon dan klaim; layanan tambahan; penerimaan di muka; pungutan; tarif pool; konsesi dan konten.
- Antar-engine: skenario apa pun (semua faktor 1, jadi pembagian faktor skenario tidak teruji); dua bahan dapur dari satu bahan gudang; bahan INTERNAL tanpa peta; porsi internal sebagian; laba antar-engine dalam persediaan (harga transfer = biaya).
- Pool dengan jumlah basis nol di ketiga engine.
- Lapis umum: revolver (tidak bergerak); PPN atau PPh lebih bayar; pajak tangguhan negatif; bunga sewa (sewa baru mulai Maret); aset dalam penyelesaian lintas bulan (belanja dan siap di bulan yang sama); pembayaran bonus; pengukuran kembali imbalan kerja; provisi; uang muka; valas; komisi dan ongkos kirim lapis umum; setoran modal; alokasi antarentitas; umur aset habis di horizon.

## 6. Yang belum selesai

Tidak ada untuk peran penulis. Kunci hitung tangan (penyusun kunci) dan uji mutasi dengan mesin (mandor) belum dibuat.

## Revisi 11 (22 Des 2026), jenis `tb`

**Yang berubah.** K-27, K-117, K-134, K-217, K-226, dan O.2 (pembuka, `HPP`, `BIAYA_DISERAP`, `IDLE`, akun nol, kalimat penutup). O.1, O.3, P, dan `POS-RINCI.csv` tetap. KEBIJAKAN lama: `KEBIJAKAN-sebelum-revisi11.md`.

**Rakitan.** Sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan KEBIJAKAN yang ada. Bahan PRD-47 sudah beku sejak kerja 10, jadi suntingan PRD-47 di revisi 11 tidak ikut masuk. Yang diubah: `bagian_AE.md` dan `bagian_FP.md`.

**Pemeriksaan.**
- `periksa_rev11.py`: 0 beda. `hasil.csv` 8.304 dari 8.304 sel lama sama; `tb_akhir.csv` 537 dari 540, tiga yang beda adalah `HPP`. `BIAYA_DISERAP` dan `HPP` menurut kalimat O.2 cocok 6 dari 6. Jumlah akun neraca nol. Akun laba rugi + laba kumulatif = `IDLE` = 17,781 / 35,958 / 44,061 juta.
- `hitung_tangan.py` diperbarui (biaya konversi, kedua akun): pos laporan 123 dari 123, akun TB 549 dari 549, pos rinci 336 dari 336, sel antara 1.176 dari 1.176.

**Mutasi: 25 baris, semua terpasang.** Belum diuji dengan mesin; `MUTASI.csv` di akar masih yang lama. Sel berubah menurut `bukti_mutasi.py` (laporan / akun TB / rinci):
- diganti potongannya: `klaim bahan ditolak bernilai nol` (57 / 30 / 54);
- baru: `energi dapur tidak masuk biaya konversi` (54 / 18 / 9) dan `perlengkapan meja tidak dibebankan ke zona` (54 / 15 / 6);
- tiga mutasi lama yang mengubah upah, energi, atau overhead dapur kini juga mengubah `BIAYA_DISERAP`, jadi jumlah sel akun TB di tabel bagian 4 naik untuk ketiganya: energi dapur 32, penyusutan hak guna 7, upah dapur 18.

Tidak ada mutasi untuk rumus utang kontraktor dan pengurangan biaya proses pada klaim, karena hasilnya sama di masukan ini.

**Keraguan baru.** `BIAYA_DISERAP` berlabel "diserap ke persediaan dan aset biologis", padahal di paket ini menu tidak pernah bersaldo; akun ini murni lawan `HPP`. Tidak ada keraguan baru atas rumus.
