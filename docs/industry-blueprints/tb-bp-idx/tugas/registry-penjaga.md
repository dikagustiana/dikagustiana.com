Kamu PERBAIKAN REGISTRY, paket kerja "pembagi tanpa penjaga". Bahasa Indonesia. Kamu boleh membaca semua berkas di /home/claude kecuali `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt` (boleh DIPAKAI skrip bangun, jangan dibuka atau dikutip). Pemilik sudah menyetujui perbaikan celah registry yang berulang; ini paket pertama.

## Masalah
Banyak rumus registry membagi tanpa penjaga. Bila pembaginya nol (produk yang tidak lewat suatu proses, kanal tanpa stok, engine tanpa armada sendiri, lini yang dikosongkan), mesin memberi GALAT yang merambat sampai CEK_NERACA dan laba bersih. Akibatnya 30-an paket memakai "isian pengganjal" di data rekaan. Daftar kasus: `kerja/CELAH-REGISTRY.md` (cari "penjaga", "bagi nol", "pembagi", "pengganjal", "diakali") dan `backtest/<KODE>/CATATAN-PAKET.md`.

## Yang harus kamu pahami dulu
- Rantai bangun: `alat/bangun_semua.sh` (bangun_registry → skrip kuli → tambal_* → gabung_spec → bersihkan_peta → tambah_meta → cek_semua). Registry hasil ada di `kerja/bp/` dan paket di `kerja/paket/<KODE>/`. Pola skrip tambal yang idempoten: `alat/tambal_gerak.py`, `alat/tambal_kapasitas.py`. Aturan blok: `kerja/bp/BP-SKEMA.md`. Validator: `alat/periksa_bp.py` dan ujinya `alat/uji_periksa.py`.
- Mesin: `mesin/hitung.py`, `mesin/rumus.py`, `mesin/MESIN.md` (tata bahasa rumus, JIKA, KOSONG, perilaku bagi nol). Pembangkit workbook `model/bangun_excel.py` menerjemahkan rumus registry ke Excel.
- `backtest/<KODE>/paket/` adalah SALINAN `kerja/paket/<KODE>/` yang dibuat `alat/siapkan_backtest.py`; sesudah registry dibangun ulang salinan itu harus diperbarui (salin isi folder paket saja; jangan menimpa KEBIJAKAN.md, masukan, kunci, atau berkas lain di folder back test).

## Tugas
1. INVENTARIS: dengan skrip (simpan di `alat/analisis_pembagi.py`), daftar semua operasi bagi di registry L1, L2 semua engine, dan L3 semua paket; tandai mana yang sudah dijaga dan mana yang belum; untuk yang belum, apakah nilainya sampai ke baris laporan (L1.15.*, neraca, arus kas) atau hanya memo/cek. Tulis ringkasannya di `kerja/PENJAGA-PEMBAGI.md`.
2. RANCANGAN penjaga, dengan dua kelas yang dibedakan tegas:
   a. Rasio, tarif, rata-rata, pos memo, dan kasus pembilang pasti nol saat pembagi nol (harga rata-rata tanpa stok, biaya per unit tanpa produksi): saat pembagi nol hasilnya nol.
   b. Pembagian yang MEMBAGI UANG (alokasi pool, pembebanan biaya ke produk/kanal/engine): penjaga TIDAK BOLEH menghilangkan uang. Bila pembagi nol sementara uangnya tidak nol, uang itu harus tetap sampai ke laporan lewat pos yang benar menurut pola yang sudah ada di registry (misalnya beban kapasitas menganggur), atau biarkan apa adanya dan catat sebagai belum diperbaiki. Jangan menebak perlakuan akuntansi baru; bila ragu, jangan diubah dan catat.
3. IMPLEMENTASI sebagai skrip tambal baru `alat/tambal_penjaga.py` (idempoten; menegaskan/assert baris yang diubahnya; dipasang di `alat/bangun_semua.sh` sesudah `tambal_gerak.py`), atau di sumber skrip kuli L3 bila baris L3 dibangkitkan di sana; pilih yang membuat bangun ulang dua kali menghasilkan md5 sama. Kolom teks registry tidak boleh memuat angka atau kata terlarang (validator menolak). Tambahkan bagian baru di `kerja/bp/BP-SKEMA.md` lewat sumbernya (lihat bagaimana §12 ditambahkan).
4. Dalam paket ini JANGAN mengubah data rekaan (`backtest/*/masukan`, `skenario_*`): isian pengganjal dibiarkan supaya uji netral bisa persis. Buat daftar pengganjal yang sekarang bisa dicabut di `kerja/PENJAGA-PEMBAGI.md` (paket kerja berikutnya).

## Aturan teknis yang tidak boleh dilanggar
- `backtest/PRD-03/kunci.csv` tidak boleh diubah (md5 berawalan 8066396b) dan back test PRD-03 harus tetap 201 dari 201. Tidak ada kunci paket lain yang boleh diubah.
- Perubahan harus NETRAL bila pembagi tidak nol.
- Tidak melonggarkan validator, pembanding, atau uji supaya lulus. Tidak menetapkan toleransi.
- Setiap perubahan rumus diuji dengan harapan yang dihitung TERPISAH dari rumusnya (skrip uji baru `backtest/uji_penjaga.py`: minimal satu kasus kelas a dan satu kasus kelas b di E2 pada PRD-03 dengan angka hitung tangan yang ditulis di skrip sebelum mesin dijalankan), lalu uji mutasi (`--mutasi`: rusak tiap penjaga yang diuji, harus tertangkap). Neraca seimbang saja bukan bukti.
- Jangan mengubah `mesin/hitung.py` kecuali terbukti perlu; bila perlu, jelaskan dan buktikan netral.

## Bukti wajib (jalankan dan laporkan angkanya; simpan garis dasar SEBELUM mengubah apa pun)
1. Garis dasar: untuk semua paket yang punya `backtest/<KODE>/masukan/isian.csv` (79 paket), jalankan mesin ke folder sementara dan simpan hasil.csv dan galat.csv.
2. Sesudah perubahan dan penyegaran salinan paket: hasil.csv tiap paket identik sel demi sel dengan garis dasar pada semua sel yang sebelumnya bukan GALAT; laporkan jumlah sel GALAT sebelum dan sesudah per paket, dan pastikan tidak ada sel yang dulu bernilai lalu jadi GALAT atau berubah.
3. Back test ber-kunci tidak berubah: PRD-03 201/201; PRD-01 231; OPS-31 387; OPS-40 291 dari 294; PRD-07 368 dari 372; OPS-41 396; OPS-46 396; OPS-54 378; OPS-64 366 dari 369; OPS-67 423 (`python3 -I backtest/bandingkan.py <KODE>` dari folder backtest sesudah menjalankan mesin ke `<KODE>/keluaran`).
4. `bash alat/bangun_semua.sh` dua kali: 80 paket 0 gagal dan md5 seluruh `kerja/bp` + `kerja/paket` sama di kedua bangun.
5. `python3 -I alat/uji_periksa.py` (0 gagal; tambah uji negatif untuk penjaga baru bila validator diberi aturan baru), `bash alat/uji_semua.sh` (80 ok), `mesin/uji/uji_mesin.py` (122 lulus), `backtest/uji_gerak.py` dan `--mutasi`, `backtest/uji_ambang.py`, `mesin/uji_gerak_engine.py --benih 1`, `mesin/uji_neraca_dim.py --benih 1` dan `--benih 2` (laporkan jumlah SEIMBANG/GALAT sebelum dan sesudah; sebelumnya 79 seimbang dan OPS-33 galat).
6. Workbook: `bash model/uji_semua_workbook.sh` (sekitar 20 menit; jalankan di latar dengan batas waktu cukup; hasil di `/tmp/uji_wb.txt`): 79 paket tetap 0 galat rumus dan cocok penuh dengan mesin. Bila terjemahan Excel perlu disesuaikan dengan bentuk penjaga baru, ubah `model/bangun_excel.py` secara kompatibel.
7. `backtest/uji_penjaga.py` dan `--mutasi`.

## Laporan akhir (paling banyak 25 baris)
Jumlah pembagian: total, sudah dijaga, dijaga sekarang kelas a, dijaga sekarang kelas b, sengaja tidak diubah (dengan alasan singkat dan letak daftarnya); berkas yang dibuat dan diubah; angka tiap bukti 1–7; daftar pengganjal yang kini bisa dicabut (jumlah dan letak daftarnya); yang belum selesai. Bila sebuah bukti gagal dan tidak bisa diperbaiki tanpa melanggar aturan, KEMBALIKAN keadaan (bangun ulang tanpa skrip tambalmu) dan laporkan apa adanya.
