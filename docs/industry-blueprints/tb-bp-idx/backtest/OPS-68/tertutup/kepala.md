# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-68 (agensi periklanan terpadu: fee kreatif dan media pihak ketiga)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus OPS-68:
- engine **E12, media pihak ketiga** ("engine media"): perantara belanja media. Tiga kanal berperan agen (pendapatan hanya komisi, rebate, dan fee kinerja) dan satu kanal berperan prinsipal (blok titik reklame dibeli lalu dijual);
- engine **E8, fee kreatif** ("engine kreatif"): jasa berbasis jam orang, yaitu retainer bulanan dan proyek kampanye;
- lapis khusus OPS-68: isian per engine (id berakhiran `_E12` atau `_E8`) dan tenaga pitch yang menambah orang kelompok penjualan.

Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `masukan/`, dan BP-SKEMA §1–§3. Masukan sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Tanda † di nomor berarti isi kebijakan lapis umum **disesuaikan** untuk paket ini; jangan menyalin hitungan paket lain untuk nomor itu. Angka contoh hanya penanda untuk memeriksa hitungan; sumber angka tetap `masukan/`. Tiga angka berurutan selalu berarti Januari; Februari; Maret.

Penomoran bagian B sampai E: K-10 sampai K-37 untuk engine media (subbagian .1), K-110 sampai K-137 untuk engine kreatif (subbagian .2), K-140 sampai K-143 untuk aliran antar-engine (E.3).

**Cara membaca baris Input di bagian B sampai E.** Id lapis khusus `L3.OPS68.<NAMA>_E12` mengisi `L2.E12.<NAMA>`, dan `L3.OPS68.<NAMA>_E8` mengisi `L2.E8.<NAMA>`. Bila keduanya disebut, isian ada di id lapis khusus dan id engine **tidak** diisi. Id engine yang disebut sendirian diisi langsung.

Istilah tetap di dokumen ini:
- **kanal** = dimensi `c`, enam di lapis umum: `media televisi` ("televisi"), `media digital dan performa` ("digital"), `media luar ruang` ("luar ruang"), `media cetak dan radio` ("cetak"), `retainer kreatif`, `fee proyek kampanye`;
- **lini** = lini jasa engine kreatif: `retainer kreatif bulanan` ("retainer") dan `proyek kampanye dan produksi konten` ("proyek"). Retainer hanya dijual di kanal `retainer kreatif`, proyek hanya di kanal `fee proyek kampanye`; pasangan lini × kanal lain nol;
- **NTB** = nilai transaksi bruto, yaitu nilai media yang dibayar pengiklan (K-11); **pemilik media** = pemasok engine media;
- **unit** = slot, seribu tayang, atau titik reklame di engine media; akun retainer atau kampanye di engine kreatif;
- **bahan** = bahan cetak contoh dan properti produksi, satu macam, hanya di engine kreatif.

Urutan hitung yang aman: B.1, C.1, D.1 (media), B.2, C.2, D.2 (kreatif), H (SDM; butuh upah harian kedua engine), I dan J (aset, sewa), E (pool, beban pokok, aliran antar-engine), lalu F, G, dan K sampai N.

---

