Kamu PERBAIKAN REGISTRY, paket kerja keenam: "OPS-33 bisa dihitung". Bahasa Indonesia. Kamu boleh membaca semua berkas di /home/claude kecuali `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt` (boleh DIPAKAI skrip bangun, jangan dibuka atau dikutip).

## BACA DULU
`tugas/registry-penjaga.md`, `tugas/registry-rute.md`, `tugas/registry-sisa.md` (aturan teknis dan bukti wajib berlaku sama), `kerja/TINJAUAN.md` (cari OPS-33), `kerja/CELAH-REGISTRY.md` (cari OPS-33), `model/MULTI-ENGINE.md`, `backtest/PERAN.md`, `tugas/TAMBAHAN.md`, dan satu contoh paket multi-engine yang sudah jadi (mis. `backtest/OPS-76`, `model/susunan_ops76.py`, `model/uji_ops76.sh`, `model/uji_ubah_ops76.py`).

## Masalah
OPS-33 (E1+E2+E5) satu-satunya paket yang galat sampai neraca apa pun datanya: `L3.OPS33.KIRIM_KE_DAPUR` (dimensi produk E1) merujuk baris berdimensi bahan E2 tanpa peta produk ke bahan, dan `HARGA_TRANSFER` sebaliknya.

## Yang diminta
1. Rancang penghubung paling sederhana yang sesuai tata bahasa rumus dan validator: isian peta produk E1 ke bahan E2 di lapis khusus OPS-33 (teks anggota, pola seperti isian teks lain mis. rute), netral bila tidak diisi (tanpa peta = tidak ada kiriman, bukan galat). Jangan membuat perlakuan akuntansi baru; penjualan antar-engine dieliminasi seperti paket multi-engine lain. Bila mesin perlu kemampuan baru untuk merujuk lewat peta, kemampuan itu harus netral bagi 79 paket lain dan diuji di `mesin/uji/`.
2. Skenario REKAAN `skenario_ops33/tulis_masukan.py`, `backtest/OPS-33/masukan`, `CATATAN-PAKET.md` (tanpa kunci tangan, sama seperti paket tanpa kunci lain).
3. Workbook: `model/susunan_ops33.py`, `model/uji_ops33.sh`, `model/uji_ubah_ops33.py` (minimal 6 kasus, salah satunya mengubah peta atau harga transfer); daftarkan di `model/uji_semua_workbook.sh` dan `uji_struktur_multi.py`.

## Bukti wajib
Bukti 1–6 `tugas/registry-rute.md` dengan garis dasar baru: 79 paket lain identik; kunci tidak berubah (PRD-03 201/201, md5 berawalan 8066396b); bangun dua kali md5 sama; seluruh rangkaian uji termasuk `uji_sisa.py`; `uji_gerak_engine` dan `uji_neraca_dim` kini tanpa galat OPS-33; regresi workbook. Untuk OPS-33: harapan kiriman, harga transfer, eliminasi, dan laba dihitung TERPISAH dengan tangan di skrip uji sebelum mesin dijalankan, lalu uji mutasi; neraca seimbang saja bukan bukti. Excel lawan mesin cocok penuh, 0 galat rumus, uji ubah semua kasus.

## Laporan akhir (paling banyak 20 baris)
Rancangan; baris yang ditambah/diubah; angka tiap bukti; yang belum selesai. Bila bukti gagal dan tidak bisa diperbaiki tanpa melanggar aturan, KEMBALIKAN keadaan dan laporkan apa adanya.
