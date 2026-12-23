# SELISIH back test PRD-07 (engine E4), 18 Des 2026

Kunci disusun penyusun terpisah dari `KEBIJAKAN.md`, tanpa membaca registry, mesin, atau keluaran mesin. md5 `kunci.csv` 196627e3, `kunci_rinci.csv` f26d5fc0; keduanya tidak diubah sesudah mesin dijalankan.

## Hasil
- Pos laporan dan akun TB: 368 cocok dari 372.
- Pos rincian engine: 483 cocok dari 483.
- Uji mutasi: 24 tertangkap dari 24.

## Klasifikasi selisih
| No | Pos | Selisih | Klasifikasi | Tindakan |
|---|---|---|---|---|
| 1 | Aset modal kerja, liabilitas modal kerja, jumlah aset, jumlah liabilitas; Februari saja | Sama besar di keempatnya: 139.506.599 = PPN lebih bayar 129.506.599 + PPh lebih bayar 10.000.000 | **Beda kebijakan, perlu keputusan pemilik** | Dibiarkan; kunci dan registry tidak diubah |

Sebab: di Februari saldo PPN dan utang PPh sama-sama lebih bayar. Kunci mengikuti kalimat K-82 dan K-84 (lebih bayar disajikan sebagai aset). Rumus lapis umum membiarkan saldo itu bertanda negatif di liabilitas modal kerja. Laba, ekuitas, kas, dan aset bersih sama; yang berbeda hanya jumlah aset dan jumlah liabilitas, sama besar.

Kalimat K-82 dan K-84 yang sama ada di KEBIJAKAN PRD-01, OPS-31, dan OPS-40; di sana tidak pernah teruji karena pajaknya selalu kurang bayar. KEBIJAKAN OPS-41 menulis perlakuan bertanda (sesuai rumus) dan kuncinya cocok.

**Belum selesai, keputusan pemilik:** pajak lebih bayar disajikan (a) sebagai aset, sehingga rumus lapis umum diubah dan kunci OPS-41 dihitung ulang penyusunnya, atau (b) tetap bertanda di liabilitas, sehingga kalimat K-82 dan K-84 di empat dokumen kebijakan dibetulkan dan kunci PRD-07 dihitung ulang penyusunnya. Secara penyajian laporan, (a) yang lazim.

## Yang perlu diketahui tentang kekuatan bukti ini
1. Kebijakan bagian B sampai E ditulis pihak yang membaca rumus; kunci membuktikan kesesuaian dengan kebijakan tertulis, bukan kebenaran akuntansinya.
2. Sembilan galat mesin di pos memo rasio lapis khusus (biaya bakalan per kg masuk, FCR) karena pembagi nol pada kelompok tanpa ekor masuk atau tanpa pertambahan bobot. Tidak masuk laporan. Celah registry: pembagi tanpa penjaga.
3. Keraguan penulis yang ikut terbawa apa adanya: umur dan bobot seluruh kelompok diganti angka ekor masuk pada bulan ada ekor masuk; pembelian ternak masuk pembelian bahan; pembagi tanpa penjaga dapat mematikan laporan bila kelompok dipanen habis. Lihat `tertutup/CATATAN-PENULIS.md`.
4. Tidak teruji: lihat `CATATAN-PENYUSUN.md`.
