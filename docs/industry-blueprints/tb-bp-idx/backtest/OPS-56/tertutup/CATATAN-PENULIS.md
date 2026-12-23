# CATATAN PENULIS KEBIJAKAN OPS-56 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Dasar dan pemeriksaan sendiri
- Registry L1, L2-IF, dan L2-E5 identik (`cmp`) dengan OPS-40, 43, 48, 51, dan 55. Bagian A, F–N, O.2, dan P diturunkan dari OPS-43 (PPN hidup di sana) lewat `buat_bagian.py`; tiap penggantian harus kena tepat sekali. Bagian B–E, O.1, dan O.3 ditulis untuk paket ini.
- `hitung_tangan.py` lawan keluaran mandor `/tmp/s7/f/OPS-56` (mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel; POS-RINCI 40 pos, 423 dari 423 sel; TB 120 akun × 3 = 360 sel, 0 beda; semua baris yang dihitung 1.764 sel, 0 beda. 30 akun TB tidak punya baris di hitung tangan karena bernilai nol di mesin.
- Batas bukti: `hitung_tangan.py` ditulis oleh pihak yang membaca rumus, sebelum kalimat kebijakan final, dan lapis umumnya turunan skrip OPS-55. Kecocokannya membuktikan pemahaman atas rumus, bukan bahwa kalimatnya cukup jelas bagi pembaca lain. Itu baru teruji oleh penyusun kunci.
- `periksa_penulis.py`: semua 151 input engine dan lapis khusus disebut; tidak ada id asing, sisa penanda, atau rujukan K-nn yatim. Satu temuan "fungsi rumus" adalah potongan id input porsi garis lurus, bukan rumus.
- `bukti_mutasi.py`: 25 dari 25 mutasi mengubah pos kunci di hitung tangan. Uji dengan mesin tetap tugas mandor.

## K-nn lapis umum yang disesuaikan
Dibanding OPS-43, isi yang berubah: K-01, 05, 07, 08, 40–45, 50, 52, 55, 56, 58, 60–66, 71, 80, 81, 83–86, 90, 92–96, 100–104. Yang khas paket ini: selisih sewa garis lurus keluar dari dasar piutang dan PPN (K-80, K-90); perolehan properti di PPN masukan, neraca, dan arus kas investasi (K-81, K-102, K-103); insentif dan aset sewa garis lurus di aset modal kerja (K-95); komisi lapis umum kosong, komisi agen lewat beban penjualan khusus (K-41, K-44); rugi pelepasan (K-63).

## Blok shift dan tarif pool
Engine E5 tidak punya blok shift. Tarif pool listrik, air, dan pemeliharaan alat ketiganya diisi dan teruji.

## Keraguan atas rumus (urut penting)
1. **Bangunan tidak disusutkan.** `SALDO_PROPERTI` hanya bertambah perolehan (Rp420 M), sedangkan `PENYUSUTAN_PROPERTI` berlabel "Penyusutan bangunan" padahal isinya `POOL_PENY` dari register sarana gedung. Laba terlalu tinggi sebesar penyusutan bagian bangunan. (Celah 1 CATATAN-PAKET.)
2. **Saldo pembuka insentif dan sewa di muka tidak pernah dilepas.** `GARIS_LURUS` hanya melihat arus sejak Januari 2027, jadi insentif pembuka 2,5 miliar dan sewa di muka pembuka 1,9 miliar menempel selamanya. Pendapatan terlalu tinggi, dan dasar tagihan serta PPN keluaran ikut terlalu tinggi.
3. **Komisi agen dibebankan sekaligus.** `KOMISI_AGEN` memakai nilai sewa seluruh masa dan langsung ke `BEBAN_JUAL_LAIN` (264,6, 163,6, 601,8 juta), padahal kontribusi fit-out atas perjanjian yang sama ditangguhkan. Dua biaya perolehan sewa diperlakukan berbeda. Dasar luasnya juga memuat perpanjangan. (Celah 8.)
4. **Perataan bulan bebas dan tagihannya tidak tersambung.** `SEWA_EFEKTIF` meratakan `BULAN_BEBAS` ke seluruh luas, termasuk perjanjian lama, sedangkan `TARIF_TAGIH` memakai `PORSI_BEBAS_BERJALAN` yang diisi bebas. Tidak ada yang menjamin aset sewa garis lurus habis di akhir masa sewa. `SELISIH_SEWA` juga dihitung sebelum `DISKON`, jadi tagihan implisit = luas × tarif tagih − potongan yang dihitung dari sewa efektif, bukan dari tarif tagih.
5. **Uang jaminan perpanjangan dan isian luas.** `DEPOSIT_MASUK` memakai `M2_BARU` (menurut label termasuk perpanjangan) dengan jaminan penuh, sedangkan `DEPOSIT_KELUAR` mengecualikan yang diperpanjang; jaminan lama tidak diperhitungkan (celah 2). Masukannya sendiri tidak seragam: anchor Januari diperpanjang 300 m² tetapi `M2_BARU` kosong, dan Maret diperpanjang 2.000 m² tetapi `M2_BARU` 500. Kebijakan menyuruh membaca isian apa adanya.

Keraguan lain (lebih kecil):
- `MUKA_SEWA` dihitung dari pendapatan garis lurus **bulan yang sama**, termasuk luas yang sedang bebas sewa, lalu ⅙ atau ⅓ langsung diperhitungkan di bulan itu.
- `M2_KOSONG` bisa melebihi luas yang habis (anchor Februari 500 m² habis, 1.607 m²-bulan kosong) dan seluruhnya jatuh di satu bulan. Dengan `M2_DIMINTA` yang diisi terpisah, luas kosong bisa terhitung dua kali.
- PPh final sewa tanah dan bangunan tidak punya baris; seluruh laba kena tarif umum (celah 7). Perlakuan pajaknya tidak saya periksa ke peraturan.
- `ASET_KONTRAK` ditambahkan di atas piutang tanpa mengurangi dasar tagihan (semua paket E5).
- `BIAYA_OPS_GEDUNG` tidak memuat asuransi, mutu, dan SDM operasi, jadi `NOI_BULAN` dan `IMPLIED_CAP` (10–15% setahun) terlalu bagus. `NOI_BULAN` juga memuat pendapatan garis lurus nonkas.
- Air penyewa dibebankan tetapi tidak dipulihkan. Tarif pemulihan listrik tidak diindeks, sedangkan biayanya diindeks.
- Beban pokok lini pendukung nol; upah juru parkir jatuh ke kedua zona menurut jam orang zona.
- Label `F_PROPERTI` tidak cocok dengan isinya; `F_PIUTANG` tanpa cadangan (celah 6).

## Mutasi yang hanya tertangkap sebagian kunci (menurut hitung tangan)
- "faktor serap tanpa okupansi normal": akun TB `IDLE` dan kunci rinci saja; beban pokok laporan tetap karena hanya memindahkan angka antara overhead zona dan beban menganggur.
- "dasar tagihan memuat selisih sewa garis lurus", "PPN tidak terutang saat sewa di muka diterima", "insentif sewa tidak masuk aset modal kerja", "perolehan properti tanpa PPN masukan", "jaminan dipotong tidak masuk pendapatan lain", "beban kapasitas menganggur tidak masuk beban pokok": laporan dan TB, tidak menyentuh pos rinci.

## Cabang tak teruji (masukan ini)
- Hari tutup; minimum tagihan; klaim; pungutan; harga USD; pembelian terpotong nol; pool tanpa basis; basis upah BORONG.
- Permintaan melebihi kapasitas pada zona kantor (pada zona ritel **teruji**, Januari); permintaan negatif karena luas kosong lebih besar dari luas diminta.
- Batas nol tarif bagi hasil omzet: omzet × persen selalu di atas sewa efektif pada anchor dan lini; pada kantor keduanya nol.
- Pasangan zona × kategori lain (misalnya anchor di zona kantor); sewa bagi hasil dan area promosi di zona kantor.
- Habisnya masa insentif dan masa sewa di muka di dalam horizon (masa terpendek 3 bulan); masa yang berubah antarbulan.
- Potongan sewa anchor; hari belum bernota anchor dan lini.
- Porsi penjualan internal; blok konsesi; blok konten.
- Revolver: penarikan, pelunasan, plafon, dan bunganya (saldo nol sepanjang horizon).
- Saldo PPN, utang PPh, dan pajak tangguhan negatif; lantai nol PPh; rugi fiskal awal; setoran modal; PPh final; talangan; derivatif; kas dibatasi; selisih kurs.
- Pembayaran bonus (bulan 12); sisa masa saldo pembuka biaya dibayar di muka; uang muka dan pengiriman lapis umum; komisi lapis umum; jumlah orang khusus; aset yang umurnya habis dalam horizon; laba pelepasan (yang teruji rugi).
- Semua input skenario L1.17 kosong. Enam baris AKTUAL lapis khusus dan CEK yang merujuknya hanya bermakna di bulan aktual.

## Celah registry baru
Belum tercantum di CATATAN-PAKET: selisih sewa dihitung sebelum potongan dan perataan bulan bebas yang tidak tersambung ke tagihan (keraguan 4); luas kosong lebih dari sebulan jatuh di satu bulan; `BIAYA_OPS_GEDUNG` tanpa asuransi, mutu, dan SDM; air penyewa tanpa pemulihan. CATATAN-PAKET menyebut galat bagi nol di `REVERSION`; pada registry terkini galat itu sudah tidak ada. Pasangan yang tidak hidup kini bernilai −100%, yang menyesatkan walaupun hanya memo.

## Berkas
`buat_bagian.py` membaca `bagian_BE.md`, `bagian_O1.md`, `bagian_O3.md` (ditulis tangan) dan berkas bagian OPS-43, lalu menulis `bagian_A.md`, `bagian_FN.md`, `bagian_OP.md`, dan `../KEBIJAKAN.md`. Bila berkas OPS-43 berubah, jangan dijalankan ulang tanpa memeriksa hasilnya. Lainnya: `hitung_tangan.py`, `periksa_penulis.py`, `buat_pos_rinci.py`, `buat_mutasi.py`, `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md`.

## Revisi 11 (22 Des 2026)

**Yang mengenai paket ini** (registry dibandingkan dengan arsip KERJA-10): akun `HPP` untuk `L2.E5.BIAYA_BAHAN_T` dan `BIAYA_BAHAN_Q` (R-b07), akun `KAPITALISASI_BUNGA` untuk `L2.E5.BUNGA_KAPITAL` (R-b11, nol), batas `L2.E5.UTANG_KONTRAKTOR` (R-b06, laten). Masukan sama dengan arsip.

**Yang berubah di dokumen:** K-17 dan isi akun TB di O.2. `POS-RINCI.csv` tetap.

**Pemeriksaan:**
- `periksa_rev11.py`: 4.584 dari 4.584 sel lama sama; sel baru hanya dua akun itu. Akun `HPP` dihitung ulang dari kalimat K-24, K-26, dan K-27 dengan masukan (dari mesin hanya volume terjual dan volume layanan) dan cocok di tiga bulan, juga lewat pembelian dikurangi kenaikan saldo. Jumlah akun neraca nol; jumlah akun laba rugi + laba kumulatif = saldo `IDLE` di tiga bulan.
- `hitung_tangan.py` (diberi akun HPP) lawan mesin sesudah revisi: pos laporan 123 dari 123; pos rinci 423 dari 423 sel; TB 366 dari 366 sel (122 akun). `bukti_mutasi.py`: 26 dari 26 mengubah pos kunci.

**Mutasi:** semua mutasi lama masih terpasang tepat sekali. Ditambah satu: "biaya bahan zona dinilai harga beli bulan itu" (`L2.E5.BIAYA_BAHAN_T`), sehingga menjadi 26. Cabang konstruksi dan bunga dikapitalisasi tidak diberi mutasi karena nol di masukan ini. Uji dengan mesin tetap tugas mandor.

**Rakitan:** `buat_bagian.py` membaca tiga berkas bagian OPS-43. Sebelum disunting, rakitannya sama byte demi byte. Ketiga berkas dibekukan sebagai `beku_OPS-43_bagian_A.md`, `_FN.md`, `_OP.md`, diambil dari arsip KERJA-10 karena bagian OP di OPS-43 sudah berubah ketika saya membekukannya. Dengan bahan beku, rakitan versi lama tetap sama byte demi byte dengan `KEBIJAKAN-sebelum-revisi11.md`. Skrip kini hanya membaca `tertutup/` paket ini; catatan lama bahwa ia membaca OPS-43 tidak berlaku lagi.

**Keraguan baru:** Tidak ada keraguan baru. `IDLE` tetap tanpa akun lawan (menunggu keputusan pemilik); selisih TB dengan laba sama persis dengan saldonya.
