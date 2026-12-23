# Revisi 10: perubahan kebijakan OPS-49

Boleh dibaca penyusun kunci. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah

- **K-134 (dihapus).** Engine layanan tidak lagi mencatat utang gaji sendiri. Nomornya tidak dipakai ulang.
- **K-56.** Rumus utang gaji lapis umum tetap. Ditegaskan bahwa inilah satu-satunya utang gaji di paket ini, untuk kelima kelompok termasuk LANGSUNG.
- **K-96.** Liabilitas modal kerja tidak lagi memuat utang gaji engine layanan. Pos lainnya tetap.
- **K-116.** Dasar PPN keluaran layanan kini dasar tagihan ditambah uang muka kontrak yang diterima bulan itu. Saldo pembuka uang muka kontrak dianggap sudah dipungut PPN-nya sebelum horizon, jadi tidak ditambahkan. Dasar tagihan dan dasar piutang tidak berubah.
- **K-80.** Dasar PPN mengikuti K-116, sehingga uang muka kedua engine masuk dasar pada bulan diterima. PPN tetap nol karena porsi kena PPN keempat penjamin nol.
- **K-155.** Baris "dasar PPN" dan "liabilitas operasi lain" untuk engine layanan disesuaikan dengan dua perubahan di atas.
- **K-115.** Blok ini tetap kosong dan nol. Ditambahkan arti isian baru "sisa masa saldo pembuka aset pengembangan" dan cara penagihan ulang perjalanan bila blok itu dihidupkan.
- **K-71.** Cara hitung tetap; hanya angka contoh kas sebelum revolver dan tarikan revolver yang diperbarui.

Laba rugi tidak berubah. Yang bergerak: kas, liabilitas modal kerja, saldo laba, arus kas operasi, revolver, dan jumlah-jumlah yang memuatnya.

## Bagian O dan P

- **O.1, pos rinci diganti:** `L2.E8.UTANG_GAJI` keluar; `L2.E8.IF_DASAR_PPN` masuk (dasar PPN keluaran engine layanan per penjamin, sebelum porsi kena PPN). Jumlah pos tetap 40.
- **O.2, akun TB:**
  - `K8_HPP` kini muncul dan berisi **hanya** biaya bahan layanan, bukan seluruh beban pokok engine layanan;
  - `KAPITALISASI_BIAYA` akun baru, nol di ketiga bulan;
  - `K8_UTANG_GAJI` tidak ada lagi;
  - kalimat kontrol TB: yang masih perlu ditambahkan hanya pemakaian bahan bangsal. Bahan bangsal tetap tanpa akun beban.
- **P(b):** layanan dikerjakan per lini ditambahkan ke daftar pembagi yang dijaga; tidak mengubah angka.

## Masukan yang berubah

| Berkas | Baris | Perubahan |
|---|---|---|
| `masukan/isian.csv` | `L2.E8.HARI_UTANG_GAJI` | dibuang (dulu 3) |
| `masukan/saldo_awal.csv` | `L2.E8.UTANG_GAJI` | dibuang (dulu 25.000.000) |
| `masukan/saldo_awal.csv` | `L1.13.SALDO_LABA` | 7.864.243.440 menjadi 7.889.243.440 |
| `masukan/tb_awal.csv` | `K8_UTANG_GAJI` | dibuang (dulu −25.000.000) |
| `masukan/tb_awal.csv` | `SALDO_LABA` | −7.864.243.440 menjadi −7.889.243.440 |
