# OPS-33 (E1+E2+E5): catatan paket

**Paket ini TIDAK punya kunci hitung tangan.** Data REKAAN: `skenario_ops33/tulis_masukan.py` → `masukan/`. KEBIJAKAN.md masih kerangka dari
`siapkan_backtest.py`. Aliran antar-engine (kiriman, harga transfer, eliminasi, selisih laba) dihitung tangan di `backtest/uji_ops33.py`.

## Riwayat
- Des 2026 (awal): BERHENTI di langkah 1. `L3.OPS33.KIRIM_KE_DAPUR` (dimensi produk gudang) merujuk beli bahan dapur berdimensi bahan tanpa peta,
  `L3.OPS33.HARGA_TRANSFER` sebaliknya; galat indeks tak terikat apa pun datanya (MESIN.md §9.3).
- Des 2026 (paket kerja registry keenam, `tugas/registry-ops33.md`): penghubung `L3.OPS33.PRODUK_ASAL[m]` (BP-SKEMA §16, `alat/tambal_ops33.py`).
  Paket kini bisa dihitung: 0 galat, neraca seimbang tiap bulan.

## Cerita bisnis rekaan
Restoran dengan dapur sentral dan gudang bahan, satu outlet, Januari–Maret 2027 (BP):
- **Gudang bahan (E1):** daging dan ayam beku, sayur dan buah segar, bahan kering dan bumbu (kg). Tidak menjual ke luar; kanal satu-satunya
  `dapur outlet` (PORSI_INTERNAL 1). Rata-rata bergerak, stok target lead time + siklus + par level, waste dan buang umur dari stok awal, tolak saat terima.
- **Dapur (E2):** menu makanan utama, minuman, camilan dan dessert; stasiun persiapan dapur sentral (susut persiapan), masak dapur outlet, rakit dan
  kemas. Bahan protein, sayur dan buah, bahan kering dan bumbu dari gudang (INTERNAL); susu dan minuman dasar serta kemasan dibeli langsung (BELI).
  Kanal dine-in, take-away, delivery online (diskon promo 10%, komisi aplikasi 20% di beban penjualan).
- **Ruang makan (E5):** area duduk utama (100 kursi) dan teras (40 kursi, Februari 10 ditutup); cover = transaksi × cover per transaksi; biaya
  layanan per cover; perlengkapan meja.
- Pendapatan 1,34 / 1,19 / 1,47 miliar; laba sebelum pajak 134 / 24 / 176 juta; kas akhir 1,18 / 1,21 / 1,03 miliar (tanpa rekening koran).

## Aliran antar-engine
1. **Peta bahan dapur → produk gudang** (`PRODUK_ASAL`, nama sengaja beda): protein ← daging dan ayam beku; sayur dan buah ← sayur dan buah segar;
   bahan kering dan bumbu ← bahan kering dan bumbu. Kiriman gudang per produk = beli dapur bahan yang produk asalnya produk itu; harga transfer
   bahan = biaya per unit gudang produk asalnya. Penjualan gudang ke dapur 322 / 288 / 350 juta = `L2.IF.PDPT_INTERNAL`, dieliminasi sekali dari
   pendapatan dan beban pokok; `CEK_TRANSFER_RP` dan `CEK_BAHAN_KELUAR_MASUK` nol.
2. **Cover ruang makan → volume dine-in menu** (cover × porsi per cover).
3. **Biaya bersama lapis umum** 60% dapur, 30% ruang makan, 10% gudang.
4. **Kanal dine-in** dipakai dapur dan ruang makan.

## Bukti
- `backtest/uji_ops33.py`: 98 pemeriksaan, 0 gagal (varian V0 dasar, V1 harga daging +10%, V2 peta sayur dikosongkan, V3 dua bahan satu produk,
  V4 skenario bahan +5%, V5 skenario volume +10%); harapan kiriman, harga transfer, beli dapur rupiah, penjualan internal, pendapatan konsolidasi,
  beban pokok konsolidasi, cek keluar-masuk, dan selisih laba sebelum pajak dihitung tangan sebelum mesin. `--mutasi`: 8 dari 8 tertangkap.
- Workbook `model/o33x.xlsx` (`model/uji_ops33.sh`): 0 galat rumus, Excel lawan mesin 3.537 dari 3.537, cek neraca dan Jumlah cek 0.
  `model/uji_ubah_ops33.py`: 7 kasus cocok penuh (harga transfer, kiriman, cover, porsi bersama, dapur, gudang dengan pemenuhan 95%, skenario).

## Celah registry BARU (tidak diperbaiki)
1. Skenario volume berlaku dua kali pada volume dine-in: `L3.OPS33.VOL_DINE_IN` dibentuk dari `L2.E5.TERJUAL` (sudah dikali skenario volume),
   lalu `L2.E2.VOL_JUAL_BP` mengalikannya lagi (V5: 11.088 → 12.196,8 porsi makanan dine-in Januari, faktor 1,21 bukan 1,1).
2. Memo `L3.OPS33.BIAYA_RESEP_PORSI` memakai `HARGA_TRANSFER` untuk semua bahan, jadi bahan BELI bernilai nol di food cost teoretis (memo).
3. Bahan INTERNAL tanpa peta dibeli dapur dengan harga nol (pengisi `HARGA_LOKAL` bersaringan INTERNAL); terlihat di `CEK_BAHAN_KELUAR_MASUK` (V2).
4. Bila peta dikosongkan semua, gudang tanpa kegiatan → bagi nol `L2.E1.UPAH_PRODUK` (kelas b tanpa pos sisa yang sudah dikenal, PENJAGA-PEMBAGI.md).

## Belum
- Tanpa kunci hitung tangan untuk laporan penuh; KEBIJAKAN.md bagian B–E belum ditulis.
- Mengubah peta di Excel butuh bangun ulang workbook (atribut statis).
- `L3.OPS33.HARI_WIP_PREP` sengaja kosong (tanpa barang dalam proses).
