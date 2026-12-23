# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-52 (penyedia tenaga alih daya: pendapatan per orang-bulan ditempatkan)

Paket: lapis 1 umum, engine E8 (jasa berbasis orang: peran, jam tertagih, lini jasa, dan biaya layanan per lini), lapis khusus OPS-52 (orang-bulan dari posisi kontrak dan posisi kosong, tarif dari biaya per orang + markup + eskalasi, jam tenaga tetap dan pengganti, rekrutmen, seragam, lembur). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E8 dan lapis khusus OPS-52. Angka contoh diambil dari masukan atau dihitung darinya; bila berbeda dari `masukan/`, yang berlaku `masukan/`.

Urutan hitung yang aman: K-12 (orang-bulan), K-13 sampai K-19 (tarif, pendapatan, dasar tagihan), K-20 (jam per orang-bulan), K-21 butir 1 (jam dibutuhkan), K-10 (tenaga pengganti dan jam tersedia; tenaga pengganti **dihitung dari** jam dibutuhkan), sisa K-21 dan K-22, K-23 sampai K-27 (seragam, rekrutmen), H (SDM), I dan J (aset, sewa), D dan E (pengembangan, pool, beban pokok), lalu F, G, dan K sampai N.

Istilah tetap di dokumen ini:
- **orang-bulan** = satuan jual (satu orang ditempatkan selama satu bulan penuh); "unit terjual" lapis umum berarti orang-bulan ditagih;
- **lini penempatan** = lini jasa di engine;
- **jenis klien** = kanal di lapis umum;
- **tenaga tetap** = peran `tenaga penempatan tetap`, digaji bulanan (kelompok LANGSUNG); **tenaga pengganti** = peran `tenaga pengganti dan harian`, dibayar per jam;
- **jam alat** = jam pemakaian peralatan pos dan kendaraan.

---

