# SELISIH back test OPS-64 (engine E9), 18 Des 2026

Kunci disusun penyusun terpisah (agen Opus) dari `KEBIJAKAN.md`, tanpa membaca registry, mesin, atau keluaran mesin menurut pernyataannya. md5 `kunci.csv` f62b91fa, `kunci_rinci.csv` c58308a1; dicatat sebelum mesin dijalankan dan tidak diubah.

## Hasil
- Pos laporan dan akun TB: 366 cocok dari 369.
- Pos rincian engine: 588 cocok dari 588.
- Uji mutasi: 24 tertangkap dari 24.

## Klasifikasi selisih
| No | Pos | Selisih | Klasifikasi | Tindakan |
|---|---|---|---|---|
| 1 | `AKUN:K13_BEBAN_PENDUKUNG`, tiga bulan | Mesin jauh lebih besar dari kunci | **Beda penyajian (kebijakan diam), perlu keputusan pemilik** | Dibiarkan; kunci dan registry tidak diubah |

Sebab: di registry dua baris berakun jasa pendukung investasi: biaya jasa pendukung (yang dihitung kunci) dan biaya bersama yang diserap engine, yaitu biaya SDM yang juga sudah tercatat di akun gaji menurut sifat. Jadi di `tb_akhir.csv` biaya SDM itu muncul dua kali: sekali menurut sifat, sekali sebagai reklasifikasi ke akun ini. Laba rugi, neraca, dan arus kas cocok.

Pola yang sama berlaku untuk akun beban kapasitas menganggur di engine lain (reklasifikasi dari akun menurut sifat); di sana penyusun kunci kebetulan menebak sama dengan model.

**Belum selesai, keputusan pemilik:** akun reklasifikasi fungsi (kapasitas menganggur, biaya bersama diserap) tetap berakun sendiri di templat TB, atau dijadikan pos laporan tanpa akun supaya neraca saldo tidak memuat biaya yang sama dua kali.

## Yang perlu diketahui tentang kekuatan bukti ini
1. Kebijakan bagian B sampai E ditulis pihak yang membaca rumus; kunci membuktikan kesesuaian dengan kebijakan tertulis, bukan kebenaran akuntansinya.
2. Keraguan penulis yang terbawa apa adanya: dividen bisa negatif bila laba investee negatif; pembagi tanpa penjaga (harga beli, lembar beredar); saldo PPh final tidak pernah bergerak; nilai wajar yang dikeluarkan dari koreksi fiskal tidak dibalik saat pelepasan. Lihat `tertutup/CATATAN-PENULIS.md`.
3. Engine ini tidak punya pool, jadi blok tarif pool tidak berlaku.
4. Tidak teruji: lihat `CATATAN-PENYUSUN.md`.
