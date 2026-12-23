# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-53 (jasa manajemen fasilitas terpadu: kontrak bulanan per m² dan pekerjaan tambahan per order)

Paket: lapis 1 umum, engine E8 (jasa berbasis orang: peran, jam tertagih, lini jasa, dan biaya layanan per lini), lapis khusus OPS-53 (luas dilayani dan order tambahan, tarif dari biaya dasar + markup, jam orang dari produktivitas m², potongan KPI dari jam pos kosong, material, subkontraktor, dan jam peralatan per satuan lingkup). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E8 dan lapis khusus OPS-53. Angka contoh diambil dari masukan atau dihitung darinya; bila berbeda dari `masukan/`, yang berlaku `masukan/`.

Urutan hitung yang aman: K-10 (tenaga), K-12 sampai K-19 (volume, tarif, pendapatan, dasar tagihan), K-20 sampai K-27 (jam, material, dinas, subkontraktor), H (SDM), I dan J (aset, sewa), D dan E (pengembangan, pool, beban pokok), lalu F, G, dan K sampai N.

Istilah tetap di dokumen ini:
- **lingkup** = lingkup layanan = lini jasa di engine; lima **lingkup kontrak** (kebersihan, keamanan, mekanikal elektrikal, taman, pest control) dan satu lingkup **pekerjaan tambahan**;
- **satuan lingkup** = satuan jual: **m² dilayani selama sebulan** untuk lingkup kontrak, **order** untuk pekerjaan tambahan; "unit terjual" lapis umum berarti satuan lingkup ditagih;
- **lokasi** = lokasi pelanggan = kanal di lapis umum;
- **material** = bahan habis pakai di engine (dua macam);
- **jam alat** = jam pemakaian peralatan dan kendaraan lokasi.

---

