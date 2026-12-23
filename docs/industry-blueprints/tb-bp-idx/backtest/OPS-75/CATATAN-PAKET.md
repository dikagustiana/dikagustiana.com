# CATATAN PAKET OPS-75 (engine E5): workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel dibandingkan dengan mesin hitung sel demi sel, dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Pemegang tiga perjanjian konsesi jasa:
- **Jalan tol** (aset takberwujud). Sudah beroperasi; 160 lajur-km. Haknya diamortisasi menurut lalu lintas. Ada provisi pelapisan ulang, denda pelayanan di Februari, dan pelebaran lajur di Maret.
- **Jalur rel** (aset keuangan). Perpanjangan jalur sedang dibangun. Piutang konsesinya berbunga efektif. Pembayaran ketersediaan masuk di Maret, kompensasi tarif diklaim tiap bulan.
- **Bandara** (campuran, 40% dijamin). Terminal baru sedang dibangun dan bunganya dikapitalisasi. Ada liabilitas pembayaran tetap (tambahan Rp10 M di Februari) dan provisi.

Kanal pendapatan: pengguna tunai, pengguna uang elektronik (biaya penerbit 1%, potongan langganan), maskapai dan operator kereta, penyewa komersial (minimum kontrak, bagi hasil omzet, sewa di muka, jaminan), pemberi konsesi (kompensasi), dan konstruksi. Tarif tol naik 5% di Maret lewat tarif usulan.
- Pendapatan: Rp62,7 M (Jan), 50,1 M (Feb), 70,8 M (Mar). Angka ini termasuk pendapatan konstruksi 20,9 / 16,7 / 29,2 M.
- Laba bersih: 11,4 / 6,5 / 12,2 M.
- Kas akhir: 61,0 / 40,0 / 40,0 M. Rekening koran terpakai 15,6 M di Februari dan 27,1 M di Maret, karena konstruksi dan angsuran Rp15 M per bulan.

Tidak ada nama perusahaan, orang, merek, atau kota.

Masukan ada di `masukan/`, dibuat oleh `skenario_ops75/tulis_masukan.py`. Lapis umum disalin dari OPS-40 lalu ditulis ulang sesuai skala. Saldo laba pembuka adalah penyeimbang. `tb_awal` berjumlah nol dan selaras dengan `saldo_awal`; skrip memeriksanya, termasuk tujuh akun konsesi K17.

## Input lapis khusus
- **Dihidupkan:** 57 dari 58 baris ASUMSI L3.OPS75. Semuanya diisi di lapis khusus, tidak di sel engine.
- **Tidak dihidupkan:** `SELISIH_TARIF_TUNDA`. Alasannya ada di celah no. 1.
- **8 baris AKTUAL tidak diisi**, karena semua bulan berstatus BP. Akibatnya 7 cek pembanding L3 (`CEK_TARIF_GL`, `CEK_LALIN`, dan lain-lain) "TIDAK dinilai" dan tidak ditampilkan.
- **Engine diisi langsung karena tidak punya pengisi L3:** basis upah, luas, lajur tutup Feb 12 lajur-km, jam orang per hari, DIO material, porsi bersama, porsi variabel pool, dan tarif pool mengikuti kegiatan (listrik dan alat per jam alat, air per unit dilayani).
- **Engine dibiarkan kosong:** `PORSI_GARIS_LURUS` (celah no. 5) dan `DEPOSIT_POTONG`.
- **Kapasitas menganggur:** utilisasi total Februari 0,767 di bawah normal 0,80, sehingga faktor serap 0,958 dan kapasitas menganggur Rp229,0 jt. Januari dan Maret di atas normal.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (Feb −1e-15, residu Decimal). Tidak ada galat, termasuk di pos memo. Hanya ada satu peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir.
- Semua CEK yang dinilai bernilai 0. Cek konsesi engine (hak/piutang/liabilitas akhir masa, hak negatif, mode) diberi tanda "TIDAK dinilai (merujuk AKTUAL)" oleh mesin, tetapi nilainya 0. Di workbook cek itu disusun ulang sebagai peringatan.
- `tb_rekon.csv`: beda hanya `UTANG_PPH` (PPh 25 kumulatif) dan `UTANG_PPN` (PPN masukan kumulatif). Polanya sama dengan OPS-40.

## Bukti workbook (`model/`)
- `uji_ops75.sh`:
  - LibreOffice 0 galat dari 2.788 rumus.
  - Excel lawan mesin: **2.175 dari 2.175 sel cocok**.
  - Cek neraca 0, jumlah cek hitungan 0, dan peringatan 0 di tiap bulan.
- `uji_ubah_ops75.py`: 7 kasus. Kasus 1–6 seluruhnya input L3 (kapasitas, tarif, konstruksi, amortisasi/bagi hasil/liabilitas, provisi/kompensasi/denda, operasi); kasus 7 engine dan skenario.
  - **6 kasus cocok penuh (2.175/2.175).**
  - **Kasus 3 cocok 2.174/2.175.** Satu sel tidak cocok: `L1.15.ARUS_KAS_BERSIH` Maret, Excel −9,5e-6 lawan mesin 0. Ini residu titik mengambang: kas ditutup rekening koran tepat di kas minimum, jadi suku-sukunya sekitar 1e10 dan nilainya seharusnya nol. Toleransi `banding.py` (mutlak 1e-6 untuk nilai nol) tidak saya ubah.
- **Regresi akhir:**
  - `uji_ops40.sh`: 2.187/2.187 lawan mesin, 114/114 lawan kunci.
  - Juga dijalankan: `uji_ops55.sh` 1.956/1.956 dan `uji_ops48.sh` 1.980/1.980.

## Berkas bersama yang diubah
**`susunan_e5.py`:** blok PILIHAN konsesi ditambahkan di akhir berkas, tanpa mengubah baris lama.
- `PENDAPATAN_KONSESI`, `BEBAN_POKOK_KONSESI`, `ASET_LANCAR_KONSESI`, `LIAB_KONSESI`, `PL_KONSESI`.
- `konsesi_luas()`, yang melengkapi hasil `perluas`:
  - hak dan aset keuangan konsesi masuk aset tidak lancar;
  - akresi menambah beban keuangan dan bunga dikapitalisasi menguranginya;
  - penambahan hak menjadi arus kas investasi.
- `KONSESI`, berisi:
  - sheet Konsesi dan blok isian KONSESI;
  - saldo awal;
  - REKON aset, liabilitas, laba rugi lain, keuangan, hak/capex, dan amortisasi;
  - peringatan porsi kanal, komisi, mode, saldo negatif, akhir masa, dan bunga dikapitalisasi.

Alasannya: OPS-75 paket pertama yang menghidupkan blok konsesi. Docstring lama, "seluruh blok konsesi belum disusun", sengaja tidak diubah supaya baris lama tetap utuh; komentar blok baru menjelaskannya.

## Celah registry yang ditemui (tidak diubah)
Yang sudah dikenal cukup dirujuk: cek pembanding aktual tidak dijaga status bulan. Baru:
1. **`SELISIH_TARIF_TUNDA` → `L2.E5.TARIF_SELISIH`.** Di engine baris ini adalah selisih sewa garis lurus: `SELISIH_SEWA` mengurangi dasar piutang dan menumpuk `SALDO_SEWA_GL`. Padahal selisih tarif akibat penundaan adalah dasar klaim kompensasi, bukan pengurang tagihan. Kalau diisi, kas tol berkurang tanpa klaim. Karena itu tidak diisi.
2. **`L2.E5.LALIN_PERIODE` menjumlah TERJUAL semua tipe, termasuk m²-hari ruang komersial.** `L3.OPS75.LALIN_TOTAL` justru mengecualikannya. Akibatnya Januari: lalu lintas tol 2.179.600 lawan 1.944.000 tanpa ruang komersial, jadi amortisasi hak tol sekitar 12% lebih besar.
3. **`BAGI_HASIL` = seluruh `PDPT_NETO_KANAL` × `PORSI_LALIN` × `PCT_BAGI`.** Bagi hasil tol ikut menghitung pendapatan aeronautika dan komersial. Dasarnya bukan pendapatan per perjanjian.
4. **`BUNGA_KAPITAL` berbasis `AWAL(SALDO_HAK[o])` utuh.** Basisnya bukan aset kualifikasian dalam pembangunan. Konsesi yang sudah beroperasi tetap mengkapitalisasi bunga atas seluruh haknya bila tarif diisi. Bagian yang dijamin (piutang) tidak ikut.
5. **`L2.E5.PORSI_GARIS_LURUS` tidak punya pengisi L3.** Catatan L3 juga tidak menyebut pilihan garis lurus.
6. **Klasifikasi arus kas tidak sejajar antarmodel.** Aset keuangan konsesi lewat `IF_ASET_OPS_LAIN` → modal kerja, jadi konstruksi model keuangan menjadi arus kas operasi. Konstruksi model takberwujud menjadi arus kas investasi (`IF_CAPEX_LAIN`). Di workbook aset keuangan disajikan tidak lancar, tetapi arus kasnya tetap operasi supaya sama dengan engine.
7. **`F_ADP` semua-atau-tidak per perjanjian.** Seluruh hak masuk ADP selama `SISA_LALIN` kosong. Bandara yang sudah berpendapatan aeronautika tetap tersaji sebagai aset dalam pengerjaan Rp330–360 M.
8. **Satuan cek kuantitas tertulis Rp:** `CEK_LALIN` dan `CEK_RENT_ROLL`.

## Yang belum selesai
- Kunci hitung tangan OPS-75: belum ada.
- `KEBIJAKAN.md` masih kerangka. Bagian B–E belum ditulis; sengaja tidak dikerjakan di tugas ini.
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-75 belum ada.
- Uji ubah kasus 3: satu sel residu titik mengambang (lihat di atas). Belum ada keputusan apakah `banding.py` perlu toleransi relatif untuk nilai nol; itu keputusan pemilik.
- Blok engine konten tayang, properti investasi, sewa garis lurus, dan insentif kontrak masih belum disusun di `susunan_e5.py`.
