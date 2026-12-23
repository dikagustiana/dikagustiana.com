# CATATAN PENYUSUN: kunci OPS-50 (REKAAN)

Kunci dihitung dari `KEBIJAKAN.md` OPS-50 dan `masukan/` apa adanya; `masukan/` tidak dibuat ulang dan tidak diubah. Skrip: `/home/claude/skenario_ops50/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Berkas ini ditulis paling akhir. Bagian A–D sudah disesuaikan ke KEBIJAKAN revisi 10; perubahan dari kunci sebelumnya ada di bagian E.

## A. Independensi

1. Berkas yang isinya dibaca: kartu dan arahan, `TAMBAHAN-KUNCI-G.md` (hanya bagian "Untuk PENYUSUN KUNCI" dan judul-judul bagian), `KONTRAK.md`, `KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-*.csv`, `AKUN-TB.csv`, dan `masukan/` OPS-50, serta contoh OPS-54 yang diizinkan (`CATATAN-PENYUSUN.md`, potongan `kunci.csv` dan `kunci_rinci.csv`, tiga skrip hitung tangan).
2. Dua hal yang perlu diketahui: (a) satu perintah `wc` memakai pola `backtest/OPS-50/*.md`, sehingga `CATATAN-PAKET.md` ikut dihitung baris dan katanya; isinya tidak ditampilkan. (b) `ls` pada `backtest/OPS-50/masukan/` dan `skenario_ops50/` menampilkan nama berkas (`tulis_masukan.py`, `o50_lihat.py`); keduanya tidak dibuka.
3. Tidak ada registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `mandor/`, `keluaran*`, `hasil.csv`, `SELISIH.md`, `MUTASI.csv` yang dibuka. BP-SKEMA §1–§3 disebut di pembuka KEBIJAKAN tetapi terlarang bagi penyusun, jadi tidak dibaca.
4. Lapis umum memakai aritmetika `skenario_ops54/hitung.py` setelah tiap butir A dan F–N OPS-50 dibaca ulang. Bagian B dan C ditulis baru; D dan E memakai pola OPS-54 yang disesuaikan. Karena itu, kesalahan tafsir lapis umum yang sama-sama ada di OPS-54 tidak akan terlihat dari kunci ini.

## B. Tafsiran yang dipakai

1. **Baris `AKUN:`** debit positif, kredit negatif; akun neraca saldo akhir, akun laba rugi kumulatif sejak Januari. Ditulis 103 akun, termasuk yang nol. `ELIMINASI` dan `MAP` dilewati karena bagian O.2 menyatakan keduanya tidak muncul di TB paket ini.
2. **`AKUN:SALDO_LABA`** = −saldo laba akhir bulan, sudah memuat laba tahun berjalan dan dividen (O.2). Di OPS-54 baris ini tidak ditulis, jadi belum ada preseden kecocokannya.
3. **Akun SDM bruto** (O.2): tidak dikurangi kapitalisasi pengembangan; pengurangnya di `KAPITALISASI_BIAYA` (kredit). `IDLE` dan `K8_BENCH` ditulis sebagai catatan tambahan di atas akun menurut sifat, sehingga jumlah semua baris `AKUN:` tidak nol.
4. **K-20, porsi QC, ulang, dan tunggu** dikenakan sebagai penjumlahan pada seluruh jam ketiga peran: jam × (1 + ulang + QC + tunggu), bukan perkalian berantai.
5. **K-21 lawan K-31 dan K-33.** Faktor serap memakai utilisasi peran penentu (tanpa lembur); upah memakai jam gabungan dengan lembur. Maret utilisasi penentu 1,0285, sedangkan porsi terserap 0,9614, jadi tetap ada beban tenaga menganggur.
6. **K-22 dan K-29a.** Dasar tarif pool 4 dan 7 adalah jam instrumen yang dibutuhkan lini (termasuk pekerjaan ulang), bukan jam instrumen tersedia K-11. Dasar tarif pool 5 adalah jam orang ketiga peran.
7. **K-23.** Pekerjaan ulang dan kedaluwarsa dikalikan berantai: × (1 + ulang) × (1 + kedaluwarsa). QC tidak menambah bahan.
8. **K-24.** Target stok = pemakaian rencana bulan berikut (sudah termasuk ulang dan kedaluwarsa) × hari stok ÷ hari kalender bulan **berjalan**; Maret memakai pemakaian Maret.
9. **K-12.** Pekerjaan tanpa tagihan ikut basis pool 6 (unit dikerjakan), jam, bahan, dan perjalanan, tetapi tidak dikalikan tolak sampel atau parameter per sampel.
10. **K-15.** Penagihan ulang perjalanan dianggap diterima tunai termasuk PPN. Ini hanya dipakai di uji kas metode langsung; arus kas laporan tidak bergantung padanya.
11. **K-64.** Pembayaran sewa hanya terisi Februari dan Maret; nilai kini memakai 30 juta untuk 36 bulan penuh.
12. **Pembulatan** `kunci.csv` ke rupiah dan `kunci_rinci.csv` ke 6 desimal: setengah dibulatkan menjauhi nol, dari pecahan persis. `L3.OPS50.HENTI_PCT` dan `PORSI_QC` ditulis sebagai pecahan, walau satuannya tertulis `%`.
13. Nomor K-34 (dihapus di revisi 10) dan K-35 tidak ada di KEBIJAKAN; tidak ada pos yang tampak kehilangan aturan karenanya.

## C. Perlakuan yang janggal secara akuntansi (dihitung menurut kebijakan, tidak dibetulkan)

1. **Saldo pembuka uang muka kontrak 200 juta tidak menambah PPN keluaran** (K-19) karena dianggap sudah dipungut sebelum horizon. Data masukan tidak memuat bukti pemungutan itu.
2. **PPN atas uang muka dianggap diterima tunai bersama uang mukanya** (K-19 butir 2, K-103), sehingga kas penerimaan uang muka lebih besar daripada nominal isian. (Utang gaji ganda yang dicatat di versi sebelumnya sudah hilang karena K-34 dihapus.)
3. **PPN masukan yang tidak dapat dikreditkan (10%) hilang** (K-81): tidak menjadi beban, tidak ada di harga bahan atau aset, dan tidak ada di utang.
4. **Piutang dengan hari piutang di atas satu bulan** (K-90): 45 dan 60 hari dihitung hanya dari tagihan bulan itu × faktor di atas 1, sehingga saldo bisa melebihi seluruh tagihan bulan itu dan ikut naik turun bersama volume satu bulan.
5. **Saldo pembuka aset pengembangan 150 juta tidak diamortisasi** (K-28), sedangkan kapitalisasi baru diamortisasi sejak bulan pengeluarannya, sebelum jelas aset siap digunakan.
6. **QC tidak menambah bahan dan jam instrumen** (K-22, K-23), padahal sampel QC memakai keduanya; sebaliknya porsi QC menambah jam petugas sampling yang tidak menangani sampel QC.
7. **Kalibrasi alat tidak menerima pool berbasis jam instrumen** (penyusutan termasuk gedung sewa, pemeliharaan, utilitas), walau memakai 80 m² gedung.
8. **Saldo pajak tangguhan negatif di Maret mengurangi jumlah aset** (K-85, K-102), dan saldo PPN atau PPh lebih bayar akan tetap di liabilitas (tidak terjadi di masukan ini).
9. **Bunga dihitung dari saldo akhir bulan lalu** (K-70), sehingga pelunasan rekening koran di Januari tidak mengurangi bunga Januari.
10. **Porsi kena PPN klinik mitra (0,2) berlaku untuk semua lini**, termasuk uji mikrobiologi.

## D. Belum selesai atau tidak teruji

1. Tidak ada pos `POS-LAPORAN.csv` atau `POS-RINCI.csv` yang dilewati.
2. Cabang yang tidak teruji masukan ini: saldo PPN dan utang PPh negatif, dasar tagihan negatif, jumlah dibeli nol, porsi terserap mengenai batas 1, amortisasi saldo pembuka aset pengembangan, plafon rekening koran habis, input skenario L1.17, valas, derivatif, uang muka pelanggan lapis umum, PPh final, ongkos kirim, pencairan pinjaman, varians.
3. `KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv`; ia memperlihatkan aritmetika, bukan hitungan kedua. Pemeriksaan yang terpisah: 102 identitas, kas metode langsung, neraca saldo dan hubungan akun laba rugi dengan laba dari baris `AKUN:`, dan angka contoh yang tertulis di KEBIJAKAN. Pemeriksaan ini tidak menangkap salah alokasi antar-lini yang jumlahnya tetap sama.

## E. Revisi 10

Dasar: `REVISI-10-KEBIJAKAN.md`, K-nn yang disebut di sana, bagian O dan P, serta masukan baru. Butir lain diandalkan pada pernyataan berkas itu bahwa tidak berubah; tidak ada salinan kebijakan lama untuk dibandingkan.

**Yang diubah di hitungan:** K-15 (× unit ditagih ÷ unit dikerjakan); K-19 butir 6 dan K-80 (dasar PPN keluaran = dasar tagihan + uang muka diterima); K-28 (amortisasi saldo pembuka ditambahkan, nol karena sisa masa kosong); K-34 dihapus dan K-96 disesuaikan. K-02, K-56, dan K-103 hanya berubah keterangannya. Uji kas metode langsung kini memuat penerimaan uang muka beserta PPN-nya.

**Pos yang berubah, kunci baru − kunci lama (Rp):**

| Pos | Januari | Februari | Maret | Sebab |
|---|---|---|---|---|
| Pendapatan bersih, laba kotor, laba usaha, laba sebelum pajak, `PDPT_TAGIH_DINAS` uji air dan lingkungan | −188.250 | −142.035 | −190.326 | K-15 |
| Beban pajak kini | −41.415 | −31.247 | −41.872 | ikut laba |
| Laba bersih, laba komprehensif | −146.835 | −110.787 | −148.455 | ikut laba |
| PPN keluaran | +27.479.292 | +16.484.376 | −20.936 | uang muka 250 juta dan 150 juta × 11%, dikurangi PPN K-15 |
| Setoran PPN | 0 | +27.479.293 | +16.484.376 | saldo bulan lalu |
| Saldo PPN | +27.479.293 | +16.484.376 | −20.935 | |
| Utang PPh, PPh tahun berjalan | −41.415 | −72.663 | −114.535 | |
| Liabilitas modal kerja | −14.120.620 | −29.345.079 | −41.693.967 | K-34 dihapus, PPN naik |
| Jumlah liabilitas | −14.120.620 | −29.345.079 | −39.593.923 | |
| Saldo laba, ekuitas | +39.853.165 | +39.742.378 | +39.593.923 | saldo laba pembuka +40 juta |
| Arus kas operasi | +25.732.546 | −15.335.247 | −12.497.343 | |
| Arus kas pendanaan | 0 | 0 | +2.100.044 | penarikan rekening koran bertambah |
| Kas akhir | +25.732.545 | +10.397.299 | 0 | |
| Jumlah aset | +25.732.545 | +10.397.298 | 0 | |

Selisih satu rupiah berasal dari pembulatan tiap pos. EBITDA dan arus kas bersih ikut berubah searah.

**Akun:** `K8_UTANG_GAJI` hilang; `K8_HPP` (272.335.667 / 495.532.127 / 808.315.539 kumulatif) dan `KAPITALISASI_BIAYA` (−21.896.729 / −51.092.367 / −65.690.186 kumulatif) baru. Akun lain yang berubah: KAS, UTANG_BANK, UTANG_PPN, UTANG_PPH, SALDO_LABA, K8_PDPT_ULANG, PAJAK_KINI. **Pos rinci:** `L2.E8.UTANG_GAJI` diganti `L2.E8.IF_DASAR_PPN`.

**Tafsiran baru yang berisiko:**
1. `L2.E8.IF_DASAR_PPN` ditulis sebelum porsi kena PPN dan tanpa penagihan ulang perjalanan (O.1), sehingga jumlahnya × 11% tidak sama dengan PPN keluaran.
2. `K8_HPP` hanya memuat biaya bahan, walau nama akunnya "beban pokok jasa".
3. K-15 memakai rasio unit seluruh lini (ditagih ÷ dikerjakan), bukan rasio per jenis pelanggan.
