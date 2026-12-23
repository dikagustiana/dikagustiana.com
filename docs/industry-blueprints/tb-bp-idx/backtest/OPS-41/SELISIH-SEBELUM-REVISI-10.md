# SELISIH back test OPS-41 (engine E6), 18 Des 2026

Kunci disusun penyusun terpisah dari `KEBIJAKAN.md`, tanpa membaca registry, mesin, atau keluaran mesin. md5 `kunci.csv` fe3086cb, `kunci_rinci.csv` 29c6aea2; keduanya tidak diubah sesudah mesin dijalankan.

## Jalan pertama
- Pos laporan dan akun TB: 393 cocok dari 396.
- Pos rincian engine: 486 cocok dari 486.

## Klasifikasi selisih
| No | Pos | Selisih | Klasifikasi | Tindakan |
|---|---|---|---|---|
| 1 | `AKUN:ARM_DARURAT`, tiga bulan | Mesin tepat dua kali kunci | **Salah model (mesin)** | Diperbaiki |

Sebab: baris isian lapis khusus (biaya kerusakan) dan sel engine yang diisinya sama-sama berakun perbaikan darurat, dan `mesin/hitung.py` menjumlahkan keduanya ke `tb_akhir.csv`. Laba rugi, neraca, dan arus kas benar; yang berganda hanya saldo akun di neraca saldo. Pola yang sama ada di 11 baris pada 6 paket (OPS-30, OPS-37, OPS-38, OPS-41, OPS-44, PRD-72).

Perbaikan: baris pengisi yang akunnya sama dengan sel tujuannya tidak ikut dijumlahkan; uangnya ditampung sel tujuan. Registry tidak diubah, jadi tiap driver tetap punya akun penampung.

## Sesudah perbaikan
- Pos laporan dan akun TB: 396 cocok dari 396. Rinci 486 dari 486.
- Uji mutasi: 25 tertangkap dari 25.
- Regresi: PRD-03 201 dari 201 (md5 kunci 8066396b), PRD-01 231, OPS-31 387, OPS-40 291 dari 294 (tetap), uji mesin 122 lulus, uji gerak 0 gagal, uji ambang 0 gagal, uji gerak engine 98 lulus 0 gagal, neraca berdimensi 79 seimbang dan OPS-33 galat (lama).

## Yang perlu diketahui tentang kekuatan bukti ini
1. Kebijakan bagian B sampai E ditulis pihak yang membaca rumus; kunci membuktikan kesesuaian dengan kebijakan tertulis, bukan kebenaran akuntansinya.
2. Pajak lebih bayar di paket ini mengikuti rumus (bertanda di liabilitas). Itu berlawanan dengan kunci PRD-07; lihat keputusan terbuka di `PRD-07/SELISIH.md`.
3. Keraguan penulis yang terbawa apa adanya: unit keluar armada hanya mengurangi jumlah unit tanpa nilai buku atau hasil jual; cicilan penyusutan tidak turun saat unit dilepas; uang jalan dan biaya kerusakan ikut dasar PPN masukan. Lihat `tertutup/CATATAN-PENULIS.md`.
4. Tidak teruji: lihat `CATATAN-PENYUSUN.md`.
