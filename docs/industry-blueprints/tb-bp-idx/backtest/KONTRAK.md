# KONTRAK BACK TEST DATA DUMMY (rekaan)

Tujuan: menghitung paket registry dengan data rekaan multi-bulan berdimensi, lalu membandingkannya dengan KUNCI yang dihitung tangan **tanpa** melihat rumus registry. Paket pertama: PRD-03.

Folder per paket: `/home/claude/backtest/<KODE>/`.

## Berkas masukan (dibuat penyusun skenario)
Semua CSV UTF-8, angka desimal dengan titik, tanpa pemisah ribuan. Rupiah dalam rupiah penuh. Persen sebagai pecahan (0.11 = 11%).

1. `anggota.csv`: anggota dimensi untuk paket ini.
   Kolom: `dimensi` (huruf), `lingkup` (`L1`, `E2`, `L3`, ...: lapis atau engine yang memakai huruf itu), `anggota` (nama), `atribut` (`KUNCI=NILAI;KUNCI=NILAI`, boleh kosong).
   Bila ada di sini, daftar ini menggantikan anggota di catatan baris DIMENSI registry.
2. `isian.csv`: nilai ASUMSI dan AKTUAL.
   Kolom: `id`, `indeks` (`p=Nama anggota|c=Nama anggota`, kosong bila skalar), `periode` (`2027-01` .. `2027-03`, atau `*` untuk semua bulan), `nilai`.
   Baris ASUMSI yang tidak diisi bernilai kosong (dihitung nol). Isi pada lapis paling khusus: bila sel engine diisi dari lapis 3 lewat `masuk_ke`, isi baris lapis 3-nya, bukan sel engine.
3. `saldo_awal.csv`: saldo pembuka baris SALDO per 31 Des 2026.
   Kolom: `id`, `indeks`, `nilai`. Hanya baris bertipe SALDO yang perlu saldo awal; yang tidak diisi nol.
4. `tb_awal.csv`: neraca saldo pembuka per akun TB. Kolom: `akun` (kunci akun dari `akun-tb-usulan.csv`), `nilai` (debit positif, kredit negatif). Jumlahnya harus nol.
5. `periode.csv`: satu baris per bulan. Kolom: `periode`, `hari_kalender`, `status` (`BP` atau `AKTUAL`). Untuk uji ini semua `BP`.

## Berkas kunci (dibuat penyusun skenario, dihitung tangan)
6. `KUNCI.md`: cerita bisnis, semua angka masukan dalam bahasa biasa, dan langkah hitung tangan per pos per bulan (rumus aritmetika yang dipakai ditulis di samping angkanya).
7. `kunci.csv`: kolom `pos` (id baris laporan dari `POS-LAPORAN.csv`, mis. `L1.15.PENDAPATAN`), `periode`, `nilai`. Minimal: semua pos laba rugi, semua pos neraca, arus kas operasi, investasi, pendanaan, kas akhir, saldo PPN, utang PPh. Boleh menambah baris akun TB dengan `pos` = `AKUN:<kunci akun>`.

## Berkas keluaran mesin hitung
8. `hasil.csv`: kolom `id`, `indeks`, `periode`, `nilai` untuk semua baris registry yang terhitung (indeks kosong untuk skalar; baris berdimensi satu baris per kombinasi anggota).
9. `tb_akhir.csv`: kolom `akun`, `periode`, `nilai`: saldo per akun TB per bulan. Akun neraca (aset, liabilitas, ekuitas) yang punya baris SALDO berakun = jumlah baris SALDO itu; bila rumus SALDO menetto ARUS milik akun neraca lain yang tidak punya baris SALDO (mis. SALDO_PPN dikurangi PPN masukan, UTANG_PPH dikurangi PPh 25), saldo akun lawan itu ditambahkan kembali sehingga TB menyajikan bruto per akun. Akun lain (laba rugi, dan akun neraca tanpa baris SALDO) = tb_awal + jumlah arus baris berakun. Beda ARUS lawan SALDO per akun tetap dilaporkan di `tb_rekon.csv` (Fase 6, C-01).
10. `cek.csv`: semua baris CEK per periode dan nilainya.

## Pembanding
`bandingkan.py <folder>`: kunci.csv lawan hasil.csv; selisih per pos per bulan; lulus bila |selisih| ≤ 1 rupiah per pos. Tiap selisih harus diklasifikasi di `SELISIH.md`: salah model, salah kunci, atau beda kebijakan (dengan rujukan baris registry dan langkah KUNCI).

## Larangan
- Tanpa nama perusahaan nyata, merek, kota, atau data klien. Bisnis rekaan.
- Penyusun skenario dan KUNCI **tidak membaca** kolom `rumus` registry, skrip `alat/`, `mesin/`, atau hasil mesin. Bahannya: `KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, spec flowchart paket, dan BP-SKEMA §1–§3.
