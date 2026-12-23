Kamu PERBAIKAN REGISTRY, paket kerja ketujuh: "sisa registry Fase 7". Bahasa Indonesia. Kamu boleh membaca semua berkas di /home/claude kecuali `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt` (boleh DIPAKAI skrip bangun, jangan dibuka atau dikutip). Pemilik meminta semua sisa dikerjakan sampai selesai tanpa banyak bertanya. Kamu satu-satunya agen yang boleh mengubah registry, `alat/`, `mesin/`, dan berkas bersama `model/`.

## BACA DULU
- `SERAH-TERIMA.md` (bagian 4 aturan, bagian 8 jebakan), `tugas/registry-penjaga.md`, `tugas/registry-rute.md`, `tugas/registry-sisa.md` (aturan teknis dan BUKTI WAJIB di sana berlaku sama; garis dasar baru diambil sebelum kamu mengubah apa pun; `alat/banding_garis_dasar.py`).
- `kerja/SISA-CELAH.md` §4–§5, `kerja/PENJAGA-PEMBAGI.md` §5, `kerja/CELAH-REGISTRY.md`, `kerja/bp/BP-SKEMA.md` §11–§16, `kerja/TINJAUAN.md` bagian "Fase 7 paket 1–6".

## Aturan utama paket ini
SEMUA perubahan harus NETRAL terhadap data rekaan yang ada: keluaran mesin 80 paket identik sel demi sel dengan garis dasar, kecuali sel yang memang dituju suatu butir (didaftar dengan nilai lama dan baru). Sepuluh kunci tangan tidak diubah dan hasilnya tetap: PRD-03 201/201 (md5 kunci berawalan 8066396b), PRD-01 231, OPS-31 387, OPS-40 291/294, PRD-07 368/372, OPS-41 396, OPS-46 396, OPS-54 378, OPS-64 366/369, OPS-67 423. Jangan mengubah `backtest/*/masukan`, `skenario_*`, kunci, atau `KEBIJAKAN.md`. Jangan melonggarkan validator atau pembanding, kecuali aturan validator baru yang butirnya meminta, dengan uji negatif yang membuktikan aturan itu tetap menangkap pelanggaran. Tidak menetapkan toleransi atau ambang.

## Butir kerja (berurutan; selesaikan dan buktikan satu butir sebelum butir berikutnya)
A. `HC_STASIUN` (kebutuhan operator yang dibaca cek headcount lapis umum) ikut menghitung shift tambahan yang terbuka, sejalan dengan `CEK_KAP_UNIT` dan `CEK_JAM_ORANG`. Yang boleh berubah hanya sel itu dan cek turunannya di bulan dengan shift tambahan.
B. Baris kemasan terpisah PRD-14, PRD-21, PRD-23 mengikuti usulan `kerja/SISA-CELAH.md` §4: baris ASUMSI lapis khusus "pemakaian kemasan lain per unit keluar" yang masuk ke resep engine untuk anggota bahan kemasan; netral bila kosong. Basis: per unit keluar. Data rekaan tidak diubah; uji pada SALINAN masukan di /tmp dengan anggota bahan kemasan tambahan, harapan dihitung terpisah dengan tangan sebelum mesin dijalankan, lalu uji mutasi.
C. Penjaga pembagi yang tersisa (`kerja/PENJAGA-PEMBAGI.md` §5): (1) 19 kelas a ragu: jaga dengan bentuk penjaga kelas a yang sama bila hasil nol memang benar secara akuntansi; yang tidak jelas biarkan dan tulis alasannya; (2) 7 pembagi di baris CEK: rancang aturan validator yang mengizinkan bentuk penjaga baku di CEK tanpa mengizinkan konstanta nol lain, dengan uji negatif; (3) 65 kelas b tanpa pos sisa: JANGAN membuat pos penampung baru (perlakuan akuntansi, keputusan pemilik); tulis usulan per kelompok di `kerja/PENJAGA-PEMBAGI.md` dengan pilihan dan akibatnya.
D. Celah OPS-33: skenario volume terpakai dua kali; bahan internal tanpa pemasok berharga nol. Perbaiki bila netral terhadap paket lain; sel OPS-33 yang berubah didaftar dan dijelaskan. Uji `backtest/uji_ops33.py` dan `--mutasi` bila ada; workbook OPS-33 harus tetap cocok dengan mesin.
E. Sisa pembangkit workbook: PRD-08 masih `U.ringkas_cek` (harus `MM.ringkas_cek`); cek harga kontrak OPS-46 dan PRD-60 masuk Jumlah cek; catat (tidak perlu diubah) bahwa isian teks butuh bangun ulang workbook.
F. HANYA MEMO, tanpa mengubah rumus: `kerja/RUMUS-DICURIGAI.md`. Untuk tiap rumus yang dicurigai salah (utang gaji kelompok langsung tercatat ganda di E8; PPN atas uang muka; piutang kanal agen E12; pengakuan uang muka tiket OPS-56; butir lain bertanda "kemungkinan salah registry" di `backtest/*/SELISIH.md` dan `kerja/CELAH-REGISTRY.md`): rumus sekarang dalam bahasa akuntansi, mengapa dicurigai, bukti angka dari data rekaan (hitung dampak di salinan /tmp), usulan perbaikan, paket dan kunci yang akan berubah bila diperbaiki. Susun ringkas supaya pemilik (orang finance) bisa memutuskan ya atau tidak per butir.
G. HANYA USULAN: sisi pembeli penjualan antar-engine (tambahkan ke memo yang sama: pilihan rancangan dan akibatnya).

## Bukti wajib
Butir 1–6 "Bukti wajib" di `tugas/registry-rute.md` dengan garis dasar BARU 80 paket, ditambah `backtest/uji_rute.py`, `backtest/uji_penjaga.py`, `backtest/uji_sisa.py`, `backtest/uji_ops33.py` beserta `--mutasi`. Uji baru untuk butir A dan B dengan harapan hitung tangan yang ditulis di skrip sebelum mesin dijalankan, lalu mutasi. Neraca seimbang saja bukan bukti. `bash alat/bangun_semua.sh` dua kali dengan md5 sama. `bash model/uji_semua_workbook.sh` di akhir (sekitar 10 menit; jangan menjalankan `uji*.sh` lain bersamaan): 82 baris, 0 galat rumus, cocok penuh.

## Agen lain yang bekerja bersamaan
- Penulis kebijakan dan penyusun kunci sedang bekerja di `backtest/<KODE>/` beberapa paket. Jangan menyentuh `KEBIJAKAN.md`, `POS-RINCI.csv`, `tertutup/`, `kunci*.csv`, `KUNCI.md`, `CATATAN-*.md`, `masukan/`, dan `skenario_*/`.
- Salinan `backtest/*/paket` dan `DAFTAR-INPUT.csv` disegarkan SEKALI di akhir tiap butir yang lulus bukti (pakai `alat/siapkan_backtest.py <KODE> <E..> --keluar /tmp/...` lalu salin HANYA `DAFTAR-INPUT.csv`; skrip itu menimpa KEBIJAKAN bila dijalankan tanpa `--keluar`).
- Jangan menulis ke `backtest/<KODE>/keluaran`; pakai folder di /tmp.

## Dokumen
`kerja/SISA-REGISTRY-7.md` (butir, rancangan, bukti, sel berubah, belum selesai), bagian baru di `kerja/bp/BP-SKEMA.md`, pembaruan `kerja/PENJAGA-PEMBAGI.md` §5, dan `kerja/RUMUS-DICURIGAI.md`. Kolom teks registry tanpa angka dan kata terlarang.

## Laporan akhir (paling banyak 25 baris)
Per butir: dikerjakan atau tidak dan mengapa; baris registry ditambah/diubah; angka tiap bukti; sel yang berubah (jumlah, paket, sebab); yang belum selesai. Bila sebuah bukti gagal dan tidak bisa diperbaiki tanpa melanggar aturan, KEMBALIKAN keadaan butir itu (cabut tambalmu dari `bangun_semua.sh`, bangun ulang, segarkan salinan paket) dan laporkan apa adanya. Laporan bukan bukti: mandor akan menjalankan ulang semuanya.
