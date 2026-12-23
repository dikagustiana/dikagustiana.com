# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-63 (perusahaan jasa TI: konsultasi berbasis jam, penjualan kembali perangkat dan lisensi, proyek implementasi, dan layanan terkelola)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus OPS-63.
- **E8 (konsultasi, jam tertagih):** jam konsultasi menurut waktu (T&M) dengan tiga peran konsultan dan tenaga lepas; penjualan kembali perangkat keras dan lisensi dengan pengakuan bruto untuk porsi prinsipal dan selisih harga untuk porsi agen; aset pengembangan internal; pool biaya layanan dengan tarif mengikuti kegiatan; beban tenaga menganggur.
- **E7 (proyek, persentase penyelesaian):** proyek harga tetap per milestone dan layanan terkelola berlangganan; uang muka, termin, retensi, pekerjaan tambah (VO), subkontraktor, sewa kapasitas cloud, lisensi dan cloud proyek; pool lapangan dengan tarif mengikuti kegiatan.
- **Aliran antar-engine:** 10% jam konsultasi dijual ke proyek dan dieliminasi (di proyek dicatat sebagai subkontraktor); biaya SDM operasi dan penyusutan bertujuan PABRIK dibagi 65% konsultasi, 35% proyek; keempat kanal dipakai bersama.

Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan `POS-SALDO.csv`. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus kedua engine, dengan subjudul per engine: konsultasi (E8) memakai nomor K-10 sampai K-38, proyek (E7) memakai nomor K-110 sampai K-137, dan aliran antar-engine ada di E.3 (K-140 sampai K-145, termasuk urutan hitung). Angka contoh diambil dari masukan atau dihitung darinya; bila berbeda dari `masukan/`, yang berlaku `masukan/`.

Istilah tetap di dokumen ini:
- **kanal** = salah satu dari empat kanal pendapatan paket (K-140): `jam orang (T&M)` dan `perangkat dan lisensi pihak ketiga` milik engine konsultasi, `proyek harga tetap dan milestone` dan `layanan terkelola berlangganan` milik engine proyek;
- **lini jasa** = lini engine konsultasi: jam konsultasi dan implementasi (satuan jam), perangkat keras pihak ketiga dan lisensi pihak ketiga (satuan unit);
- **kontrak** = kontrak engine proyek: proyek harga tetap per milestone ("proyek") dan layanan terkelola berlangganan ("layanan terkelola");
- **jam lingkungan** = jam pemakaian lingkungan pengembangan dan uji, dihitung terpisah di tiap engine;
- **tenaga lepas** = konsultan dibayar per jam di engine konsultasi (di peran konsultan junior).

---

