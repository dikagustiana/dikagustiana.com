Kamu PERBAIKAN REGISTRY, paket kerja kelima: "sisa celah yang muncul saat pencabutan pengganjal". Bahasa Indonesia. Kamu boleh membaca semua berkas di /home/claude kecuali `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt` (boleh DIPAKAI skrip bangun, jangan dibuka atau dikutip). Pemilik sudah menyetujui perbaikan celah registry yang berulang dan meminta dikerjakan sampai selesai.

## BACA DULU
- `tugas/registry-penjaga.md` dan `tugas/registry-rute.md`: aturan teknis dan BUKTI WAJIB di sana berlaku sama untuk paket ini (garis dasar baru diambil sebelum kamu mengubah apa pun; `alat/banding_garis_dasar.py <garis dasar> <sesudah>`).
- `kerja/PENJAGA-PEMBAGI.md`, `kerja/RUTE-PRODUK.md`, `kerja/bp/BP-SKEMA.md` §11–§14, `kerja/TINJAUAN.md` bagian "Fase 7 paket 4".
- Bagian "Pengganjal dicabut (Des 2026)" di `backtest/<KODE>/CATATAN-PAKET.md` untuk PRD-14, PRD-17, PRD-21, PRD-23, PRD-47, PRD-57, PRD-65, PRD-66, OPS-58, OPS-78.

## Butir kerja (kerjakan berurutan; tiap butir netral bila tidak diisi)
1. Penjaga pembagi `L3.PRD17.PENY_CETAKAN_UNIT` (membagi dengan rongga cetakan tanpa penjaga), lewat `alat/data/penjaga.csv`/`alat/tambal_penjaga.py` dengan bentuk penjaga yang sama. Cari baris L3 lain berpola sama yang terlewat.
2. Mesin: `mesin/hitung.py` membuat anggota semu dari kalimat catatan DIMENSI bila dimensi tidak punya anggota (lihat PRD-57). Perbaiki supaya dimensi tanpa anggota benar-benar kosong. Harus netral untuk semua paket yang ada; perbarui `mesin/MESIN.md` dan tambah uji di `mesin/uji/`.
3. `CEK_JAM_ORANG` E2 (dan E3 bila berpola sama) ikut menghitung jam operator shift cadangan/tambahan yang terbuka, sejalan dengan perbaikan `CEK_KAP_UNIT` di paket rute. Yang boleh berubah hanya sel cek itu di bulan dengan shift tambahan.
4. Tarif borongan per produk × stasiun/tahap: baris isian baru yang kosong = memakai tarif per stasiun seperti sekarang. Tampil di Asumsi workbook hanya bila diisi.
5. Catatan `L3.OPS78.REND_PCT_E3` (dan baris L3 lain) yang masih berkata "kosong = tidak dilalui": samakan dengan aturan rute (§14). Hanya teks; patuhi larangan angka dan kata terlarang di kolom teks.
6. Pembangkit workbook: baris yang nilainya galat statis sekarang dibuang diam-diam (PRD-17). Jangan dibuang diam-diam: tampilkan sebagai galat dan masuk Jumlah cek, atau bila itu mengubah workbook paket lain, jangan diubah dan laporkan.
7. HANYA bila rancangannya jelas dari catatan paket dan tidak butuh perlakuan akuntansi baru: baris kemasan terpisah di lapis khusus PRD-14 (isi sak), PRD-21 (gulungan per meter), PRD-23 (peti/karton terpisah dari drum). Bila ragu, jangan dikerjakan; tulis usulan saja.

Jangan dikerjakan: OPS-33, 65 pembagian kelas b tanpa pos sisa, alokasi mobilisasi OPS-58, cukai PRD-65, sisi pembeli penjualan antar-engine (menunggu keputusan pemilik). Jangan mengubah data rekaan paket (`backtest/*/masukan`, `skenario_*`), kunci, atau KEBIJAKAN. Jangan melonggarkan validator atau pembanding.

## Bukti wajib
Sama dengan butir 1–6 "Bukti wajib" di `tugas/registry-rute.md` (79 paket identik kecuali sel yang memang dituju, kunci tidak berubah dan PRD-03 201/201 dengan md5 kunci berawalan 8066396b, bangun dua kali md5 sama, seluruh rangkaian uji, `bash model/uji_semua_workbook.sh` di latar), ditambah `backtest/uji_rute.py` dan `backtest/uji_penjaga.py` beserta `--mutasi`. Untuk butir 3 dan 4: uji baru dengan harapan yang dihitung TERPISAH dengan tangan dan ditulis di skrip sebelum mesin dijalankan, lalu uji mutasi. Neraca seimbang saja bukan bukti. Segarkan salinan `backtest/*/paket` dan `DAFTAR-INPUT.csv` (jalankan `alat/siapkan_backtest.py <KODE> <E..> --keluar /tmp/...` lalu salin HANYA DAFTAR-INPUT.csv; jangan menimpa KEBIJAKAN.md).

## Laporan akhir (paling banyak 25 baris)
Per butir: dikerjakan atau tidak dan mengapa; baris registry yang ditambah/diubah; angka tiap bukti; sel yang berubah (jumlah, paket, sebab); pengganjal yang sekarang bisa dicabut (paket, letak); yang belum selesai. Dokumen: `kerja/SISA-CELAH.md` dan bagian baru di BP-SKEMA. Bila sebuah bukti gagal dan tidak bisa diperbaiki tanpa melanggar aturan, KEMBALIKAN keadaan butir itu dan laporkan apa adanya.
