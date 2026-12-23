# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-50 (laboratorium pengujian dan kalibrasi: pendapatan per parameter uji)

Paket: lapis 1 umum, engine E8 (jasa berbasis orang: peran, jam tertagih, lini jasa, dan biaya layanan per lini), lapis khusus OPS-50 (volume dari sampel, jam analis dan petugas sampling, porsi QC dan pekerjaan ulang, bahan per injeksi, perjalanan sampling per km). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E8 dan lapis khusus OPS-50. Angka contoh di dalam kurung diambil dari masukan atau dihitung darinya; bila berbeda dari `masukan/`, yang berlaku `masukan/`. Urutan hitung yang aman: B (tenaga, volume, pendapatan, K-10 sampai K-19 selain K-15), C (jam, bahan, perjalanan; lalu K-15), H (SDM), I dan J (aset, sewa), D dan E (pengembangan, pool, beban pokok), lalu F, G, dan K sampai N.

Istilah tetap di dokumen ini:
- **parameter** = satuan jual (satu jenis pengukuran atas satu sampel); "unit terjual" lapis umum berarti parameter ditagih;
- **jenis pelanggan** = kanal di lapis umum;
- **jam instrumen** = jam alat di engine;
- **perjalanan sampling** = perjalanan dinas di engine;
- **uang muka kontrak** = uang dari pelanggan (K-19); **uang muka dinas** = uang ke petugas sampling (K-26). Keduanya pos yang berbeda.

---

