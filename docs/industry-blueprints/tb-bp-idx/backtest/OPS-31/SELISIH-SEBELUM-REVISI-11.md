# SELISIH back test OPS-31 (engine E1), 18 Des 2026

Kunci disusun penyusun terpisah dari `KEBIJAKAN.md`, tanpa membaca registry, mesin, atau keluaran mesin. md5 `kunci.csv` 3beb61bb, `kunci_rinci.csv` 0d7d6186; keduanya tidak diubah sesudah mesin dijalankan.

## Jalan pertama
- Pos laporan dan akun TB: 381 cocok dari 387.
- Pos rincian engine: 309 cocok dari 309.

## Klasifikasi selisih
| No | Pos | Selisih | Klasifikasi | Tindakan |
|---|---|---|---|---|
| 1 | `AKUN:PENYISIHAN_PERS`, tiga bulan | Tanda terbalik: kunci kredit, mesin debit | **Salah model (mesin)** | Diperbaiki |
| 2 | `AKUN:PENGURANG_PRINSIPAL`, tiga bulan | Tanda terbalik: kunci kredit, mesin debit | **Salah model (mesin)** | Diperbaiki |

Sebab: `mesin/hitung.py` menetapkan saldo normal akun aset sebagai debit kecuali nama berawalan akumulasi atau cadangan, dan semua akun beban sebagai debit. Penyisihan penurunan nilai persediaan adalah kontra aset, dan pengurang beban pokok bersaldo kredit. Laba rugi, neraca, dan arus kas tidak terpengaruh; yang salah hanya penyajian dua akun itu di `tb_akhir.csv`. Buktinya juga ada di masukan: `tb_awal.csv` memuat penyisihan dengan tanda kredit.

Perbaikan: awalan penyisihan (aset) dan pengurang beban (beban) ditambahkan ke aturan tanda. Di 80 paket hanya dua akun ini yang terkena.

## Sesudah perbaikan
- Pos laporan dan akun TB: 387 cocok dari 387.
- Pos rincian engine: 309 cocok dari 309.
- Uji mutasi (`backtest/uji_mutasi_kunci.py OPS-31`): 20 tertangkap dari 20.
- Regresi: PRD-03 201 dari 201 (md5 kunci 8066396b), PRD-01 231 dari 231 dan 225 dari 225, uji mesin 122 lulus, uji gerak 0 gagal, uji ambang 0 gagal, neraca berdimensi 79 seimbang dan OPS-33 galat (lama).

## Yang perlu diketahui tentang kekuatan bukti ini
1. `KEBIJAKAN.md` bagian B sampai E ditulis oleh pihak yang sudah membaca rumus registry. Kunci membuktikan mesin menghitung sesuai kebijakan tertulis, bukan bahwa kebijakannya benar secara akuntansi.
2. Penyusun kunci tidak membuka berkas terlarang; hanya nama beberapa berkas di folder PRD-01 yang terlihat lewat daftar isi folder.
3. Lapis umum menyalin pola hitung tangan PRD-01, jadi bukan pengujian baru atas lapis umum, kecuali blok yang ditambah penyusun: provisi, pengukuran kembali imbalan kerja, pajak tangguhan, uang muka pelanggan dan pemasok.
4. Pemetaan akun laba rugi di kunci adalah tafsiran penyusun (kebijakan tidak menyebut akun). Semua 88 akun ternyata cocok, termasuk `AKUN:IDLE`.
5. Tidak teruji: lihat `CATATAN-PENYUSUN.md` bagian D (plafon rekening koran, aktivitas penentu tidak berganti, kebutuhan beli tidak menyentuh nol, valas, rugi fiskal, bulan AKTUAL, dan lain-lain).
6. Satu peringatan mesin: `L2.E1.STOK_TARGET` memakai nilai bulan terakhir sendiri di ujung horizon. Kunci memakai tafsiran yang sama.
