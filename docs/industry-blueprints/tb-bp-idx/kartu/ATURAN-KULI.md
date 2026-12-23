# ATURAN KULI: berlaku untuk semua kartu K1–K8

Peran: KULI. Kerjakan hanya kartumu. Bahasa Indonesia.

## Bahan (baca dulu)
- `/home/claude/kerja/bp/BP-SKEMA.md`: standar, kolom, tata bahasa rumus, aturan validator.
- `/home/claude/alat/bangun_registry.py`: contoh lengkap. Pelajari pola fungsi `R()`, `A()`, dan `ekspor_if()`, blok engine E2, dan lapis 3 PRD-03 (makanan ringan dan roti). Ini acuan kedalaman: per bulan, per produk/kanal/stasiun/bahan, pool dan alokasi, mutasi persediaan unit dan Rp, cek, dan peta `ue_tree`/`fsli_map`/`tie`.
- `/home/claude/kerja/bp/registry-L2-E2.csv` dan `registry-L3-PRD-03.csv`: hasil yang lulus validator.
- `/home/claude/kerja/spec-induk.json`: isi flowchart per sub-industri (kunci = nama berkas, mis. `OPS-37-trucking`). Halaman `pages[].pid`, langkah `steps[].n`, `data`, `ue`, `fsli`, `ue_tree.nodes[].i`, `fsli_map.rows`, `fsli_map.tie`.
- `/home/claude/kerja/peta/PETA-<KODE>.csv`: peta otomatis langkah flowchart ke bagian BP, yang harus kamu selesaikan.

## Yang kamu tulis (hanya ini)
1. Skrip pembangun `/home/claude/alat/kuli/bangun_K<n>.py`. Impor tidak diperlukan; salin fungsi `R()`, `A()`, dan `ekspor_if()` dari `bangun_registry.py`, termasuk daftar `IFK`. Skrip ini menulis:
   - `/home/claude/kerja/bp/registry-L2-E<n>.csv` (kalau kartumu membangun engine);
   - `/home/claude/kerja/bp/registry-L3-<KODE>.csv` untuk setiap sub-industri di kartumu;
   - `/home/claude/kerja/bp/akun-tambahan-K<n>.csv` (kolom kunci, nama, lapis, jenis) untuk akun baru yang tidak ada di `akun-tb-usulan.csv`. Jenis: aset, liabilitas, ekuitas, pendapatan, beban, memo.
2. `/home/claude/kerja/peta/PETA-<KODE>.csv` versi tinjauan. Kolom tetap sama. Isi `baris_bp` dengan id baris nyata dan `status` dengan TERPETAKAN, NONKEUANGAN (dengan alasan di catatan), atau BELUM (dengan alasan).

Jangan mengubah `registry-L1.csv`, `registry-L2-E2.csv` (kecuali kartu K2 yang hanya menulis lapis 3), `akun-tb-usulan.csv`, `bangun_registry.py`, validator, berkas kuli lain, atau apa pun di luar daftar di atas. Kalau butuh baris baru di lapis 1 atau antarmuka baru, tulis sebagai **kandidat naik lapis** di laporan; jangan membuatnya sendiri.

## Aturan isi
- Engine wajib mengekspor ke-16 kunci antarmuka lewat `ekspor_if()`. Kunci yang tidak relevan diisi `L1.0.NOL`.
- Engine membawa:
  - kapasitas dan ceknya;
  - volume dan harga per anggota dimensi;
  - pendapatan bruto sampai neto;
  - pemakaian input per unit × harga;
  - upah variabel;
  - pool overhead dengan `SUSUN_g`, porsi variabel, faktor serap, kapasitas menganggur, dan alokasi;
  - mutasi persediaan atau aset operasi dalam unit dan Rp;
  - minimal satu CEK.

  Ikuti isi minimum engine di BP-SKEMA §6. Dimensi baru (kohort, proyek, armada, segmen) didaftarkan sebagai baris DIMENSI dengan satu huruf baru yang belum dipakai.
- Lapis 3:
  - anggota dimensi ditulis di catatan baris DIMENSI, dipisah titik koma;
  - driver khas memakai `masuk_ke` ke baris ASUMSI engine, dengan selektor bila hanya sebagian anggota;
  - setiap simpul `ue_tree` punya `ue_node`;
  - setiap baris `fsli_map` punya `fsli_ref` (F1, F2, …);
  - setiap `tie` punya baris CEK dengan `tie_ref` (T1, T2, …);
  - langkah merujuk `PR-E<n>.<langkah>` atau `OP-E<n>.<langkah>` yang ada di spec.
- Prinsip yang tidak ditawar:
  - tanpa angka, termasuk angka yang ditulis dengan kata;
  - tanpa nama perusahaan, merek, orang, kota, atau kode emiten (abaikan contoh emiten di spec);
  - tanpa toleransi, ambang, atau status disetujui;
  - setiap driver harus menjangkau akun penampung.
- Jangan menjalankan berkas dari folder `specs56` atau arsip apa pun.

## Cara memeriksa (wajib sampai 0 gagal)
```
python3 -I /home/claude/alat/kuli/bangun_K<n>.py
python3 -I /home/claude/alat/rakit_paket.py /home/claude/kerja/bp /home/claude/specs56/list-induk.json <KODE> /home/claude/kerja/paket/<KODE>
python3 -I /home/claude/alat/periksa_bp.py /home/claude/kerja/paket/<KODE> /home/claude/kerja/spec-induk.json /home/claude/alat/scan.json /home/claude/alat/larangan.txt
```
`<KODE>` adalah dua bagian pertama nama berkas, mis. `OPS-37`. Validator tidak boleh dilonggarkan. Kalau sebuah aturan terasa salah, laporkan dan jangan mengakalinya.

## Akhiri dengan
`/home/claude/kerja/hasil-K<n>.zip`, berisi skrip, registry, akun tambahan, dan PETA milikmu. Laporan pendek berisi:
- berkas yang diubah;
- jumlah driver (ASUMSI), akun, dan penampung baru;
- ekor keluaran `periksa_bp.py` per sub-industri;
- baris yang ragu;
- kandidat naik lapis;
- yang belum selesai.
