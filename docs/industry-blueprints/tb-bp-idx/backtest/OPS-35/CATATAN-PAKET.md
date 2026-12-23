# CATATAN PAKET OPS-35 (engine E1): workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Distributor barang teknik industri dengan satu gudang. Produknya empat: bearing dan perkakas, valve dan kabel, bahan kimia, serta alat safety dan suku cadang. Kanalnya tiga: pabrik, proyek, serta stockist dan reseller.
- Semua barang ditagih dalam USD, baik oleh pemasok impor maupun pemasok lokal (lihat celah 1).
- Volume pesanan = unit RFQ x hit rate. Volume jual = volume pesanan x pemenuhan dari stok x (1 − porsi pesanan yang ditahan karena kredit).
- Harga jual = landed cost penawaran (kurs penawaran Rp16.000) x (1 + markup kanal).
- Harga beli memakai kurs aktual: Rp16.000 / 16.350 / 16.200.
- Sebagian stok bearing dan valve dibiayai pinjaman modal kerja.
- Jam awak per trip masuk sebagai jam orang aktivitas muat dan kirim (basis upah JAM).

Alur tiga bulan:
- Februari: kurs naik sehingga margin tertekan, dan stok valve ditambah 10 hari untuk proyek.
- Maret: RFQ pabrik dan proyek turun, sehingga gudang menganggur.
- Dividen dibayar Maret.

| Pos | Jan | Feb | Mar |
|---|---|---|---|
| Pendapatan | Rp6,34 M | 6,35 M | 5,05 M |
| Laba kotor | 954 jt | 910 jt | 683 jt |
| Laba bersih | 305 jt | 260 jt | 127 jt |
| Kas akhir | 1,59 M | 1,86 M | 3,77 M |
| Pinjaman modal kerja stok | 3,23 M | 3,00 M | 2,56 M |

Masukan dibuat oleh `skenario_ops35/tulis_masukan.py`. Lapis umum disalin dari OPS-31 lalu disesuaikan:
- jumlah karyawan dan gaji (utang SDM pembuka dihitung ulang dari angka itu);
- DSO, CKPN, uang muka proyek, DPO, plafon rekening koran, pinjaman, PPh 25, dividen, dan kas minimum;
- kurs aktual `L1.1.KURS`;
- aset dan sewa diganti nama (`forklift dan rak baru`, `kantor penjualan cabang`).

Saldo laba pembuka adalah penyeimbang. `tb_awal` berjumlah nol dan selaras dengan `saldo_awal` (diperiksa skrip).

## Input lapis khusus
- **Dihidupkan:** semua 30 baris ASUMSI L3.OPS35:
  - RFQ, hit rate, markup, diskon PO, pemenuhan stok, porsi tahan kredit;
  - harga USD, kurs penawaran, bea, freight, PPJK;
  - waktu tunggu, siklus, hari pengaman dan tambahan, rusak dan kurang terima, opname, umur lama, NRV;
  - rabat pemasok, uang muka atau LC, porsi stok dibiayai, bunga modal kerja;
  - drop per rute, porsi armada sendiri, km, BBM, jam trip, tol.
- **Diisi nol atau kosong dengan sengaja:** `HARI_STOK_TAMBAH` selain valve bulan Februari; `PORSI_STOK_DIBIAYAI` untuk kimia dan safety.
- **Tidak dihidupkan:** empat baris AKTUAL (`STOK_OPNAME`, `UNIT_FAKTUR`, `PO_PEMASOK_UNIT`, `BIAYA_IMPOR_DIBAYAR`). Di bulan BP mesin mengosongkannya, sehingga empat CEK lapis khusus berstatus "TIDAK dinilai" dan tidak ditampilkan di workbook.
- **Engine yang diisi langsung:**
  - retur, layak retur, promo, komisi proyek, beban tender;
  - ukuran drop, kapasitas muat, perawatan, tarif angkut, harga BBM;
  - kapasitas dan jam aktivitas gudang, ruang, penghapusan;
  - porsi prinsipal, klaim rusak, tolak klaim, hari tagih, insentif, PP safety Maret;
  - pool gudang. `HARGA_LOKAL` sengaja kosong.
- **Kapasitas menganggur:** penentu utilisasi adalah ambil dan kemas, 0,873 / 0,946 / 0,705. Faktor serap 1 / 1 / 0,829, jadi kapasitas menganggur hanya di Maret, Rp25,6 juta. Tarif pool mengikuti jam alat diisi untuk listrik, air, dan pemeliharaan alat.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan.
- `galat.csv` hanya berisi satu peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir. Tidak ada galat, termasuk di pos memo.
- Semua CEK yang dinilai (engine dan lapis umum) bernilai 0.

## Bukti workbook (`model/`)
- `uji_ops35.sh`:
  - LibreOffice 0 galat dari 3311 rumus;
  - Excel lawan mesin cocok 3228 dari 3228 sel;
  - cek neraca 0 dan jumlah cek 0 tiap bulan.
- `uji_ubah_ops35.py`: 7 kasus, semua cocok penuh 3228/3228. Lima kasus menyentuh input lapis khusus, satu menyentuh engine, satu menyentuh skenario.
- Catatan uji: percobaan awal "stok tambahan valve Februari 20 hari" membuat pembelian valve Maret 0. Akibatnya `RABAT_PER_UNIT` dan `HARGA_BELI_NETO` valve Maret dibagi nol: di mesin GALAT, di Excel 0. Ini celah yang sudah dikenal (pembagi tanpa penjaga di pos memo; Excel menulis 0). Kasus itu dilunakkan menjadi 5 hari.
- Berkas bersama yang diubah: hanya `susunan_e1.py`. Blok pembelian valuta asing disusun: `HARGA_USD`, `L1.1.KURS`, dan `BEA_PCT` dimasukkan ke blok PEMBELIAN DAN STOK, `BULANAN`, dan `TOTAL`, lalu docstring diperbarui. Baris kosong tidak tampil, jadi perubahan ini tidak memengaruhi paket lain.
- Regresi tetap cocok penuh: `uji_ops31.sh` 2307/2307 lawan mesin dan 111/111 lawan kunci; OPS-27, 28, 29, 30, 32, 34, dan 67 juga cocok penuh.

## Celah registry baru (tidak diubah)
1. **`LANDED_ASUMSI` tidak mengenal harga rupiah.**
   - Rumusnya hanya `HARGA_USD x KURS_PENAWARAN x (1+bea) + freight + PPJK`, padahal `HARGA_JUAL_PENAWARAN` mengisi `HARGA[p,c]` semua produk.
   - Akibatnya produk yang dibeli dalam rupiah (`HARGA_LOKAL`) mendapat harga jual hanya dari freight dan PPJK. Bea juga per produk, bukan per pemasok.
   - Jalan keluar di skenario: semua produk ditagih dalam USD, termasuk dari pemasok lokal.
2. **`LABA_RUGI_KURS` menunjuk FSLI F7 "Laba/rugi selisih kurs", padahal engine mengkapitalisasi selisih kurs.**
   - Engine memasukkan selisih kurs ke `HARGA_BELI`, jadi ke persediaan dan beban pokok. `L1.12.SELISIH_KURS` tetap 0.
   - Bila baris itu dibukukan sebagai laba rugi, selisihnya terhitung dua kali. Februari Rp91,9 juta; Maret Rp36,0 juta.
   - Di workbook baris ini ditandai analisis.
3. **`GROSS_MARGIN_RP` tidak sama dengan laba kotor.**
   - Label menyebut "+ pendapatan prinsipal", tetapi rumusnya hanya `MARGIN_UNIT x VOL_JUAL_P`. Retur, biaya gudang, susut, dan rabat tidak ikut.
   - Bukti Januari: memo Rp1.136 juta, laba kotor laporan Rp954 juta. Pos memo.
4. **`MARGIN_PER_ORDER` adalah jumlah rupiah sebulan, bukan per pesanan.** Labelnya menyesatkan. Pos memo.

Celah yang sudah dikenal dan juga muncul di sini: `JAM_AWAK_UNIT` satu angka untuk semua produk; pembagi tanpa penjaga di pos memo (lihat catatan uji); empat CEK AKTUAL lapis khusus belum bisa diuji di bulan BP.

## Yang belum selesai
- Kunci hitung tangan OPS-35: belum ada.
- `KEBIJAKAN.md` masih kerangka (sengaja tidak dikerjakan di tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node OPS-35: belum ada.
- Input yang kosong di skenario (mis. `HARGA_LOKAL`, baris AKTUAL) tidak punya baris di Excel, sehingga tidak bisa diubah dari workbook.
