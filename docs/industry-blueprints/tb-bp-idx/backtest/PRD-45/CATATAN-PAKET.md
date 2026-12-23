# CATATAN PAKET PRD-45 (engine E3, data REKAAN, 3 bulan BP Jan–Mar 2027)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel sama dengan mesin hitung sel demi sel, dan uji ubah asumsi (Excel dan mesin diubah sama, lalu dibandingkan lagi). Ini bukan back test. Semua angka usulan rekaan, bukan angka yang disetujui.

## Cerita bisnis rekaan
Tambang terbuka batubara atau bijih. Penggalian dan pengupasan dikerjakan kontraktor, dibayar per bcm dengan eskalasi BBM ditambah tarif gali per ton. Crushing dan blending dikerjakan sendiri, angkutan ke pelabuhan oleh kontraktor angkut, dan pemuatan di pelabuhan sendiri.
- **Produk dan kanal:** dua produk (kualitas utama 5.200 kal, blending kualitas rendah 4.300 kal; satuan ton) dan dua kanal (kontrak pembeli utama, pembeli spot).
- **Alir:** empat tahap, yaitu penggalian dan grade control → crushing, screening, dan blending → hauling dan stockpile pelabuhan → pemuatan.
- **Produk ikutan:** low grade dan fines yang terjual.
- **Harga dan biaya:** harga daftar = harga acuan × kualitas jual/kualitas acuan × (1 + penyesuaian kanal). Royalti 7% atas harga acuan. Deplesi properti tambang dan provisi reklamasi dihitung per ton ROM. Akresi provisi 0,55%/bulan.
- **Januari:** stok pelabuhan pembuka besar, jadi produksi rendah. Utilisasi crushing (tahap penentu) 80,3%, di bawah kapasitas normal 85%, sehingga ada **kapasitas menganggur Rp 33,0 jt**.
- **Februari:** musim hujan. Henti gali 30% dan henti crushing 20%, sementara stok dibangun untuk Maret. Crushing mencapai 103,9% jam shift dasar, sehingga **1 shift tambahan (Rp 63 jt)** terbuka.
- **Maret:** penjualan naik dan shift tambahan tetap terbuka (102,1%). Rasio kupas turun ke 6,8, tetapi eskalasi BBM naik ke 3,5%. Ada dividen Rp 8 M.
- **Angka per bulan:**
  - Pendapatan Rp 20,72 / 15,68 / 24,94 M.
  - Laba kotor 38 / 35 / 40%.
  - Laba bersih Rp 5,15 / 3,47 / 6,73 M.
  - Kas akhir Rp 14,9 / 20,7 / 16,2 M. Rekening koran Rp 3 M dilunasi di Januari.
  - Saldo properti tambang naik dari 60,0 M ke 61,6 M. Provisi reklamasi naik dari 30,0 M ke 30,2 M.
  - Umur cadangan 15–23 tahun.
  - Margin, yang memang tinggi untuk barang tambang, wajar untuk skenario rekaan.

Lapis umum disalin dari masukan PRD-01, dengan anggota aset dan sewa dinamai ulang dan besaran disesuaikan. Saldo laba pembuka (Rp 12,88 M) menjadi penyeimbang neraca pembuka.

Pembangkitnya `skenario_prd45/tulis_masukan.py`, yang sekaligus memeriksa hal berikut:
- tb_awal berjumlah nol dan selaras saldo_awal;
- dimensi cocok;
- anggota lapis 3 sama dengan registry;
- tidak ada sel engine yang diisi padahal punya pengisi lapis 3;
- semua 45 ASUMSI lapis 3 terisi.

## Input lapis khusus
**Dihidupkan, semua ASUMSI lapis 3 (45):**
- penjualan dan mutu: target jual, harga acuan, kualitas acuan/rencana/jual, penyesuaian kanal;
- royalti: tarif dan hari bayar;
- batas volume: cadangan, kuota RKAB, kapasitas angkut;
- kontraktor: rasio kupas, tarif OB, eskalasi BBM, tarif gali, resep jasa, tarif dan resep angkut;
- rendemen dan koefisien ikutan: empat tahap;
- energi: solar dan listrik crushing beserta harganya;
- jam: jam mesin tiga tahap, jam orang, henti empat tahap, kapasitas normal;
- stok: hari ROM, hari stok pelabuhan, susut opname;
- tambang: pengembangan tambang, estimasi penutupan, luas lahan, pencairan reklamasi, tarif akresi.

Isian engine tanpa pengisi lapis 3 diisi di engine: lini, shift, kapasitas per jam, operator, shift cadangan dan biayanya, tarif borongan, harga dan biaya ikutan, pool overhead dan tarifnya per jam mesin, potongan dan klaim.

**Tidak dihidupkan:** semua baris AKTUAL lapis 3 (tiket ROM, bcm estimasi dan survei, timbangan, belt scale, draft survey, sertifikat kualitas, buku besar deplesi, akresi, provisi, dan beban pokok, serta luas survei), karena semua bulan berstatus BP.

Luas lahan (`LUAS_LAHAN`) terisi, tetapi hanya dipakai `CEK_LUAS` (pembanding aktual), jadi tidak menggerakkan angka laporan.

Penggalian tidak diberi jam mesin karena alatnya milik kontraktor. Utilisasinya 0, dan `HENTI_GALI` hanya menggerakkan kapasitas bulanan tahap itu.

## Galat memo dan cek
- **Galat mesin:** tidak ada. Yang muncul hanya 4 peringatan BERIKUT di bulan terakhir (K-03). Pembangkit Excel tidak melaporkan bagi nol statis.
- **Cek mesin yang dinilai, semuanya nol, kecuali:**
  - `L2.E3.CEK_KAP_UNIT[crushing]` Februari −369 t. Cek ini tidak mengenal shift tambahan (celah dikenal, sama dengan E2).
  - `L3.PRD45.CEK_DILUSI` = 100 kal/unit tiap bulan, yaitu dilusi yang memang disengaja (lihat celah 1).
- **Cek yang merujuk AKTUAL** tidak nol di bulan BP: CEK_ROM, CEK_BCM_MODEL, CEK_KUALITAS, CEK_SUSUT_ANGKUT, CEK_OPNAME, CEK_DEPLESI, CEK_LUAS, CEK_PROVISI, CEK_AKRESI, CEK_BIAYA_PERS, CEK_PDPT, serta engine CEK_MASSA, CEK_SUSUT_UKUR, CEK_MASSA_RANTAI, dan CEK_PAKAI_GL. Ini celah dikenal: cek pembanding aktual tidak dijaga status bulan. Cek-cek ini tidak dimasukkan ke workbook.
- **Workbook:**
  - Cek neraca 0 tiap bulan dan jumlah cek 0.
  - Cek kuota (`CEK_KUOTA`) 0.
  - Tiga cek rekonsiliasi baru (beban pokok, aset kelolaan engine, liabilitas operasi lain lawan ekspor engine) 0.

## Bukti
- **`model/uji_prd45.sh`:** LibreOffice 0 galat (2.243 rumus). Excel lawan mesin **cocok 1.992 dari 1.992 sel**. Cek neraca 0 dan jumlah cek 0.
- **`model/uji_ubah_prd45.py`:** **9 dari 9 kasus cocok penuh** (1.992/1.992 tiap kasus). 8 kasus menyentuh input lapis khusus: harga dan mutu, kontraktor dan jasa, royalti dan kuota, kapasitas crushing, reklamasi dan deplesi, rendemen dan ikutan, energi dan angkut dan stok, serta target jual dan henti. 1 kasus skenario lapis umum.
- **Regresi:** `uji_prd01.sh` cocok penuh (mesin 2.091/2.091, kunci 87/87). `uji_prd16.sh` (pemakai E3.KONTRAK) cocok penuh 2.316/2.316.

## Berkas bersama yang diubah
`model/susunan_e3.py`: ditambah blok pilihan `ASET_LAIN`, yang tidak dipakai paket lain sehingga paket lain tidak berubah. Isinya:
- `BEBAN_POKOK_ASET_LAIN`: royalti, deplesi, dan penambahan provisi di beban pokok;
- `TAMBAH_ASET_LAIN` untuk `lengkapi`: akresi di beban keuangan; provisi dan utang royalti di liabilitas; aset kelolaan engine di aset tidak lancar; pengeluarannya di arus kas investasi;
- saldo awal ketiga saldo;
- blok Produksi "ROYALTI, ASET KELOLAAN ENGINE, DAN PROVISI";
- tiga cek rekonsiliasi.

Alasannya: PRD-45 paket pertama yang menghidupkan blok royalti, aset kelolaan engine, dan provisi E3, yang sebelumnya belum disusun.

## Celah registry baru
1. **`L3.PRD45.CEK_DILUSI` bertipe CEK, padahal nilainya memang tidak nol.**
   - Catatannya sendiri menyebut "selisih adalah dilusi". Baris ini juga menggandakan `DILUSI`.
   - Mesin menilainya sebagai cek (dinilai YA) dan melaporkan 100 kal/unit tiap bulan.
   - Usul: ubah ke RUMUS/MEMO atau hapus.
   - Baris ini tidak ditaruh di workbook.

Catatan, bukan celah:
- Royalti dihitung atas harga acuan tanpa koreksi kualitas.
- Kuota dan kapasitas angkut dibandingkan dengan ton jual, bukan ton digali atau diangkut.
- `UMUR_CADANGAN` memakai ton jual.

Ketiganya pilihan desain registry yang perlu dikonfirmasi pemilik.

## Belum selesai
- Lembar Ringkasan, Sensitivitas, dan Register Node belum ada.
- Pembanding aktual belum disusun di workbook.
- KEBIJAKAN.md bagian B–E masih kerangka. Sesuai tugas, bagian itu tidak dilengkapi.
