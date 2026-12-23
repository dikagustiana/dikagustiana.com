Kamu PERBAIKAN REGISTRY, paket kerja kedua: "rute produk per stasiun dan tahap". Bahasa Indonesia. Kamu boleh membaca semua berkas di /home/claude kecuali `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt` (boleh DIPAKAI skrip bangun, jangan dibuka atau dikutip). Pemilik sudah menyetujui perbaikan celah registry yang berulang dan meminta dikerjakan sampai selesai.

## BACA DULU
- `tugas/registry-penjaga.md` (paket pertama; aturan teknis dan bukti wajib di sana BERLAKU SAMA untuk paket ini), hasilnya `kerja/PENJAGA-PEMBAGI.md`, skripnya `alat/tambal_penjaga.py`, `alat/banding_garis_dasar.py`, ujinya `backtest/uji_penjaga.py`, dan `kerja/bp/BP-SKEMA.md` §12–§13.
- `kerja/CELAH-REGISTRY.md`: cari "rute", "tidak mengenal rute", "tidak dilalui", "tidak lewat", "CEK_KAP_UNIT", "REND", "rendemen", "borong", "KAP_BULAN", "shift".

## Masalah
1. Engine E2 (stasiun) dan E3 (tahap) tidak mengenal rute: semua produk dianggap melewati semua stasiun/tahap. Akibatnya `INPUT_STASIUN` dan sejenisnya menghitung produk yang tidak lewat; `CEK_KAP_UNIT` negatif padahal kapasitas cukup; upah borongan per stasiun ikut menghitung produk yang tidak lewat; jam mesin/energi bisa terbebani ke produk yang tidak diproses.
2. E3: catatan registry mengatakan rendemen tahap yang kosong berarti rendemen penuh, tetapi mesin membaca kosong sebagai nol, sehingga tahap yang tidak dilalui harus diisi satu.
3. `CEK_KAP_UNIT` (E2/E3) memakai kapasitas shift dasar dan tidak menghitung shift tambahan yang sudah terbuka (blok ambang kapasitas, BP-SKEMA §11 atau bagian yang memuat `tambal_kapasitas.py`).
4. Periksa apakah pola yang sama ada di engine lain (mis. E1 aktivitas, E4 kandang, E5 lini, E8 lini) memakai daftar celah; perbaiki hanya bila polanya sama dan jelas.

## Rancangan yang diminta
- Blok baru yang NETRAL bila tidak diisi: isian rute per produk × stasiun/tahap (kosong = produk melewati stasiun/tahap itu, sama seperti sekarang). Bila diisi "tidak lewat", produk itu tidak menjadi input stasiun, tidak memakai kapasitas, jam, borongan, atau energi stasiun itu, dan rendemennya di tahap itu penuh. Pilih bentuk isian yang cocok dengan tata bahasa rumus dan validator (pelajari bagaimana blok lain membedakan kosong dari nol, mis. `KOSONG()`), dan yang bisa diterjemahkan `model/bangun_excel.py`.
- Rendemen kosong = penuh sesuai catatan registry, tanpa mengubah hasil bagi data yang sudah mengisi rendemen.
- `CEK_KAP_UNIT` ikut menghitung kapasitas shift tambahan yang terbuka. Ini MENGUBAH nilai cek di bulan yang membuka shift tambahan (itu memang tujuannya); semua sel lain harus identik. Laporkan persis sel mana yang berubah dan mengapa.
- Jangan menebak perlakuan akuntansi baru. Bila ragu, jangan diubah dan catat.
- Implementasi sebagai skrip tambal idempoten baru `alat/tambal_rute.py` (dipasang di `alat/bangun_semua.sh` pada urutan yang benar terhadap `tambal_kapasitas.py`, `tambal_gerak.py`, `tambal_penjaga.py`; penjaga pembagi dari paket pertama harus tetap berlaku pada rumus yang kamu ubah), bagian baru di `kerja/bp/BP-SKEMA.md`, dokumen `kerja/RUTE-PRODUK.md`.
- Workbook: susunan engine (`model/susunan_e2.py`, `model/susunan_e3.py`) menampilkan isian rute di Asumsi; baris kosong tidak tampil seperti pola yang ada.
- Dalam paket ini JANGAN mengubah data rekaan paket (`backtest/*/masukan`, `skenario_*`), kecuali satu paket uji tersendiri bila kamu memerlukannya untuk bukti (pakai salinan di /tmp). Buat daftar isian pengganjal rute yang sekarang bisa dicabut (rendemen satu, cavity, borongan dipindah, dan sejenisnya) di `kerja/RUTE-PRODUK.md`.

## Bukti wajib (sama dengan paket pertama, dengan garis dasar BARU yang diambil sebelum kamu mengubah apa pun)
1. Garis dasar 79 paket (hasil.csv, galat.csv) ke folder sementara.
2. Sesudah perubahan dan penyegaran salinan `backtest/*/paket`: semua sel identik kecuali `CEK_KAP_UNIT` di bulan dengan shift tambahan terbuka; daftar sel yang berubah per paket dengan nilai lama dan baru.
3. Back test ber-kunci tidak berubah: PRD-03 201/201 (md5 kunci berawalan 8066396b); PRD-01 231; OPS-31 387; OPS-40 291/294; PRD-07 368/372; OPS-41 396; OPS-46 396; OPS-54 378; OPS-64 366/369; OPS-67 423. Tidak ada kunci yang diubah.
4. `bash alat/bangun_semua.sh` dua kali: 80 paket 0 gagal dan md5 seluruh `kerja/bp` + `kerja/paket` sama.
5. `alat/uji_periksa.py`, `alat/uji_semua.sh`, `mesin/uji/uji_mesin.py`, `backtest/uji_gerak.py` + `--mutasi`, `backtest/uji_ambang.py`, `backtest/uji_penjaga.py` + `--mutasi`, `mesin/uji_gerak_engine.py --benih 1`, `mesin/uji_neraca_dim.py --benih 1`.
6. `bash model/uji_semua_workbook.sh` (sekitar 20 menit, jalankan di latar): 79 paket 0 galat rumus dan cocok penuh dengan mesin.
7. Uji baru `backtest/uji_rute.py`: di PRD-03 (E2) dan PRD-01 (E3), pada salinan masukan di /tmp, satu produk dibuat tidak melewati satu stasiun/tahap; harapan (input stasiun, jam, borongan, kapasitas terpakai, rendemen, HPP produk itu dan produk lain, laba) dihitung TERPISAH dengan tangan dari angka KUNCI.md dan ditulis di skrip sebelum mesin dijalankan; lalu `--mutasi` (rusak tiap rumus rute, harus tertangkap). Neraca seimbang saja bukan bukti.

## Laporan akhir (paling banyak 25 baris)
Rancangan dalam 4 kalimat; baris registry yang ditambah dan diubah per engine; engine lain yang diperiksa dan hasilnya; angka tiap bukti 1–7; sel yang berubah (jumlah, paket); daftar pengganjal rute yang bisa dicabut (jumlah, letak); yang belum selesai. Bila sebuah bukti gagal dan tidak bisa diperbaiki tanpa melanggar aturan, KEMBALIKAN keadaan (cabut skrip tambalmu dari bangun_semua.sh, bangun ulang, segarkan salinan paket) dan laporkan apa adanya.
