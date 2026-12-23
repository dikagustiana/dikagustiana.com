# Revisi 10: perubahan KEBIJAKAN OPS-68

Untuk penyusun kunci. Berkas ini hanya menunjuk apa yang berubah; cara hitung lengkap ada di `KEBIJAKAN.md`. Nomor yang tidak disebut di sini tidak berubah.

## K-nn yang berubah

| K-nn | Apa yang berubah |
|---|---|
| K-02 | Ditambah dua catatan saldo pembuka. PPN atas uang muka kontrak pembuka dianggap sudah dipungut sebelum horizon. Piutang pembuka kanal media berperan agen masih menurut cara lama, jadi kas Januari memuat penyesuaian sekali; jangan mengoreksi saldo pembukanya. |
| K-20 | Ditambah angka "PPN atas tagihan kredit". Di kanal agen PPN itu hanya atas komisi neto dan fee kinerja, bukan atas nilai media. |
| K-56 | Utang gaji lapis umum kini satu-satunya utang gaji. |
| K-71 | Hanya keterangan pemakaian rekening koran di masukan ini. Cara hitung tetap. |
| K-80 | Uang muka kontrak engine kreatif masuk dasar PPN keluaran pada bulan diterima. Pendapatan yang kemudian diakui dari uang muka itu tidak dikenai PPN lagi. Uang muka pengiklan engine media tetap tidak kena PPN. |
| K-83, K-84 | Hanya angka contoh. Cara hitung tetap. |
| K-90 | Piutang kanal media = (tagihan kredit + PPN atas tagihan kredit) × DSO ÷ hari kalender, bukan seluruh tagihan × (1 + tarif PPN). Kanal kreatif tidak berubah. Beban cadangan kerugian ikut berubah. |
| K-96 | Liabilitas operasi lain engine kreatif kini hanya liabilitas kontrak. |
| K-115 | Penagihan ulang biaya dinas dikalikan unit ditagih ÷ unit dikerjakan. Perjalanan untuk pekerjaan tanpa tagihan tidak lagi ditagihkan ulang; biayanya tetap di beban pokok. |
| K-119 | Dasar piutang dan dasar PPN keluaran kini dua angka berbeda: dasar PPN ditambah uang muka kontrak diterima, dasar piutang tidak. Keduanya tetap dikurangi porsi penjualan internal. |
| K-128 | Blok yang tidak hidup mendapat isian sisa masa saldo pembuka. Kosong di masukan ini, jadi tidak ada angka yang berubah. |
| K-134 | **Dihapus.** Engine kreatif tidak lagi mencatat utang gaji tersendiri. |
| K-142 | Baris dasar piutang dan dasar PPN keluaran dipisah di tabel eliminasi. |
| K-143 | Ditambah baris PPN di dalam piutang; dasar PPN keluaran engine kreatif memuat uang muka kontrak; utang gaji engine dikeluarkan dari liabilitas operasi lain. |

## Bagian O dan P
- **Pos rincian diganti:** `L2.E8.UTANG_GAJI` dibuang; `L2.E12.PPN_PIUTANG` (PPN atas tagihan kredit per kanal, K-20) masuk, sesudah `L2.E12.BIAYA_LANGSUNG`. Jumlah pos tetap 40. Definisi `L2.E8.PDPT_TAGIH_DINAS` ikut berubah (K-115).
- **Akun TB dihapus:** `K8_UTANG_GAJI`.
- **Akun TB berganti isi:** `K8_HPP` kini berisi biaya bahan kedua lini (dahulu tidak dihitung), dan hanya itu.
- **Akun TB baru:** `KAPITALISASI_BIAYA`, nol di ketiga bulan.
- **Kontrol TB baru:** jumlah semua akun laba rugi tanpa `IDLE` dan `K8_BENCH` = − laba bersih kumulatif.
- **Bagian P:** unit dikerjakan per lini masuk daftar pembagi yang dijaga.

## Masukan yang berubah

| Berkas | Baris | Perubahan |
|---|---|---|
| `isian.csv` | `L3.OPS68.HARI_UTANG_GAJI_E8` | dibuang (dahulu 3) |
| `saldo_awal.csv` | `L2.E8.UTANG_GAJI` | dibuang (dahulu 130.000.000) |
| `saldo_awal.csv` | `L1.13.SALDO_LABA` | 1.404.533.870 menjadi 1.534.533.870 |
| `tb_awal.csv` | `K8_UTANG_GAJI` | dibuang (dahulu −130.000.000) |
| `tb_awal.csv` | `SALDO_LABA` | −1.404.533.870 menjadi −1.534.533.870 |

`anggota.csv` dan `periode.csv` tidak berubah.
