# RILIS TB-BP-IDX Fase 7, kerja 11 (22 Des 2026)

Status: USULAN. Belum ada toleransi, ambang, atau persetujuan yang ditetapkan. Semua angka adalah data REKAAN.

## Isi
- `workbook/`: 81 berkas Excel. Satu per paket (80 paket, tiga laporan, 3 bulan), ditambah `PRD-03-12bulan.xlsx`.
- `kerja/bp/`: registry lapis 1, 12 engine, 80 paket lapis 3, dan `BP-SKEMA.md`.
- `kerja/paket/`: 80 paket hasil rakit.
- `mesin/`: mesin hitung. `backtest/`: masukan rekaan, kunci hitung tangan, pembanding, uji mutasi.
- `model/`: pembangkit workbook dan uji banding Excel lawan mesin.
- `skenario_*/`: hitung tangan penyusun kunci. `alat/`, `mandor/`, `kartu/`, `tugas/`: alat dan kartu kerja.
- `kerja/REVISI-11.md` dan `kerja/REVISI-11b.md`: rumus yang diubah di kerja 11 dan dampaknya per paket. Kerja 10 ada di `REVISI-10.md` dan `REVISI-10b.md`.
- `kerja/TEMUAN-KERJA-11.md`: keraguan baru dari kerja 11, belum diperbaiki.
- `STATUS.md`: keadaan, sisa pekerjaan, dan daftar keputusan pemilik.

## Yang berubah dari rilis kerja 10
- Sisa rumus yang salah jelas diperbaiki, sebagai usulan. Yang terbesar: PRD-80 (bayar gas ambil-atau-bayar bukan lagi belanja modal, umpan, dan harga gas bakar), utang kontraktor konsesi, uang muka pengiklan, piutang klaim armada, dan indeks solar OPS-44. Daftar lengkap: `STATUS.md` bagian A, A13 sampai A24.
- Angka laporan berubah di 16 paket: OPS-32, 37, 38, 39, 42, 44, 62, 68, 70, 75, 79, PRD-13, 59, 66, 77, 80.
- Susunan akun TB berubah di 50 paket: 7 dari 16 paket di atas (OPS-62, 75, 79, PRD-59, 66, 77, 80) dan 43 paket lain yang laporannya tetap. Biaya konversi pabrik, bunga, dan overhead yang masuk aset kini punya akun lawan, dan bahan layanan masuk akun `HPP`.
- Akun baru: `BIAYA_DISERAP`, `KAPITALISASI_BUNGA`, `K3_HAK_BAHAN`, `K3_BEBAN_HAK_BAHAN`.
- Data rekaan berubah di tiga paket. PRD-80: 2.000 juta saldo hak gas pindah ke akunnya sendiri. PRD-59 dan PRD-77: sisa umur kini menurun tiap bulan.
- Kebijakan 74 paket disesuaikan. Kunci 16 paket dihitung ulang seluruhnya, 42 paket hanya di baris yang kena, dan 16 paket tidak dihitung ulang karena angkanya tetap.
- Lapis umum tidak berubah. OPS-50, 52, 53, 54, 64, dan 74 tidak kena.

## Yang sengaja tidak ikut
`spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt` (memuat nama perusahaan contoh). Akibatnya dari rilis ini:
- bisa dijalankan: mesin hitung, back test, uji mutasi kunci, rakit paket, bangun dan uji workbook;
- tidak bisa dijalankan: `alat/bangun_semua.sh` secara penuh dan validator `alat/periksa_bp.py`.

Skrip memakai jalur mutlak `/home/claude`; ekstrak ke sana.

## Yang terbukti (dijalankan mandor 22 Des 2026)
- Bangun registry dua kali, md5 sama (b90b544c); 80 paket lulus validator dengan 0 gagal.
- Neraca dan kas menutup di semua paket dan bulan, di mesin dan di kunci.
- Akun laba rugi di TB sama dengan laba di semua paket, kecuali sebesar akun reklasifikasi yang belum punya akun lawan (`STATUS.md` B15).
- Kunci hitung tangan lawan mesin, 80 paket: pos laporan dan akun cocok 35.235 dari 35.304; sel rinci cocok 39.055 dari 39.060.
- Pos yang tidak cocok: 69 pos. 60 di antaranya akun bernilai nol yang tidak dikeluarkan mesin, di 11 paket: OPS-28 (3), OPS-33 (6), OPS-42 (9), OPS-44 (9), OPS-49 (6), OPS-52 (6), OPS-69 (3), OPS-73 (3), OPS-74 (3), OPS-76 (9), PRD-60 (3). Sisanya 9 beda penyajian lama: OPS-64 (3, akun beban pendukung), PRD-07 (4, pajak lebih bayar di Februari), PRD-72 (2, akun potongan). Tidak ada selisih baru akibat kerja 11. Di kerja 10 ada 84 pos. Tiga beda lama OPS-40 hilang karena kebijakan kini mendefinisikan akun `HPP` dan kuncinya dihitung ulang menurut definisi itu.
- Lima sel rinci yang tidak cocok semuanya lama, di pos upah variabel: PRD-02 (1), PRD-12 (1), PRD-18 (2), PRD-22 (1). Kunci memasukkan biaya shift tambahan ke pos itu, mesin menambahkannya di baris antarmuka; pos laporannya cocok.
- Uji mutasi: 1.927 tertangkap dari 1.927 di 73 paket; PRD-03 tidak punya `MUTASI.csv`, dan uji mutasi lamanya (`uji_mutasi.csv`) tidak diulang di kerja 11.
- Workbook: 82 baris uji, 89 workbook, 0 galat rumus, 259.755 sel cocok dari 259.755 lawan mesin. Baris kunci 1.067 dari 1.071; yang kurang hanya PRD-07 (beda penyajian lama).
- Pindaian nama terlarang atas zip rilis, termasuk isi workbook: 8.464 berkas dipindai, 0 kena. Rilis berisi 6.719 berkas dan 81 workbook; empat berkas sensitif tidak ikut.

## Yang belum
- Kunci membuktikan mesin sesuai kebijakan tertulis, bukan bahwa rumusnya benar secara akuntansi. Rumus yang masih dicurigai ada di `STATUS.md` C10 dan C11. Yang terbesar: gas susulan PRD-80 dibebankan dua kali.
- Lima akun reklasifikasi di TB menunggu keputusan pemilik.
- Yang diuji hanya 3 bulan data rekaan berstatus rencana. Bulan aktual dan cabang yang tidak terpakai di masukan belum teruji.
- Belum ada back test dengan data nyata.
