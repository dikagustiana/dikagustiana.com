# CATATAN PENYUSUN KUNCI PRD-59

Ditulis paling akhir, sesudah `kunci.csv`, `kunci_rinci.csv`, dan `KUNCI.md` jadi. Sumber: `KEBIJAKAN.md` PRD-59, `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-*.csv`, `AKUN-TB.csv`, `masukan/*.csv` (dibaca apa adanya, tidak diubah), serta pola lapis umum `skenario_prd01/hitung.py`. Tidak ada registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, keluaran mesin, `CATATAN-PAKET.md`, atau `tulis_masukan.py` yang dibuka.

Skrip: `/home/claude/skenario_prd59/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (jalankan dengan `python3 -I`). Masukan dibaca langsung dari `masukan/`, bukan disalin ke skrip.

## 1. Kalimat kebijakan yang ambigu dan tafsiran yang dipakai

| No | Kalimat / butir | Tafsiran yang dipakai | Pos terpengaruh |
|---|---|---|---|
| 1 | K-129 tabel menyebut pool 5 kebun (pemeliharaan jalan dan alat) bersifat TETAP, tetapi K-130 dan isian memberi porsi variabel 0,3 | Porsi variabel 0,3 dari isian dipakai. Karena faktor serap kebun = 1 di ketiga bulan, hasil sama dengan tafsiran lain | tidak ada (angka sama) |
| 2 | K-65 saldo pembuka biaya dibayar di muka "÷ masa manfaat yang diisi" | Saldo pembuka 60 jt ÷ 12 = 5 jt/bulan mulai Januari, plus 90 jt Januari ÷ 12 = 7,5 jt/bulan mulai Januari | AMORT_PREPAID, beban umum, PREPAID |
| 3 | K-64 sewa: PV anuitas di muka, bunga bulan mulai nol, penyusutan = PV ÷ masa sejak bulan mulai; tujuan PABRIK dibagi 85/15 | Persis begitu; penyusutan hak guna masuk pool 3 kedua engine bersama penyusutan register PABRIK | pool 3 pabrik/kebun, PENY_ROU, BUNGA_SEWA, LIAB_SEWA |
| 4 | K-63 pelepasan truk Maret | Tanpa penyusutan Maret; harga dan akumulasi per akhir Februari dihapus; rugi = 800 jt − (1.500 jt − 628,125 jt) | LABA_JUAL_ASET, beban penjualan, investasi |
| 5 | K-142(b) kuantitas transfer kayu tidak ditautkan | Pembelian kayu pabrik dihitung dari rencana pabrik (K-26), kebun menyerahkan jual × porsi kanal; selisihnya (~1e-24 m3, ~1e-18 Rp karena porsi 34 digit) ikut pembelian bersih apa adanya | utang usaha, PPN masukan (selisih jauh di bawah 1 rupiah) |
| 6 | K-10/K-128 harga bibit Januari | Saldo awal L2.E3.HPP_UNIT bibit = 1.400; Februari dan Maret = biaya per bibit barang jadi pabrik bulan sebelumnya (K-35, sesudah perubahan WIP) | pembelian bibit, aset biologis muda, penjualan internal |
| 7 | K-135 butir 2–3 | Biaya per pohon = biaya tersedia ÷ (pop. awal + masuk bruto); kematian = (mati termasuk bibit mati saat tanam + dijarangkan) × biaya per pohon | KEMATIAN_RP, BEBAN_DEPLESI, BIO_BIAYA, nilai wajar |
| 8 | K-135a penyesuaian NW | Keuntungan = target − (saldo lalu − dilepas); blok muda porsi 0 → tidak ada penyesuaian, NW terukur hanya memo | UNTUNG_NW, ASET_BIO_NW, lain-lain |
| 9 | K-52/K-56 upah harian, borongan kebun, dan biaya shift | Ketiganya masuk UPAH_HARIAN kelompok LANGSUNG, ikut dasar utang gaji (× hari gaji ÷ D), tidak kena BPJS, lalu dibagi 15% ke produk dan 85% ke kohort lewat jam orang | UPAH_HARIAN, UTANG_GAJI, upah langsung, seluruh biaya produk/kohort |
| 10 | O.2 dan KONTRAK butir 9 untuk akun TB | `AKUN:UTANG_PPN` = −(saldo awal + keluaran kum. − setoran kum.), `AKUN:PPN_MASUK` = masukan kum.; `AKUN:UTANG_PPH` = −(saldo awal + beban kum.), `AKUN:PPH25` = angsuran kum. (bruto, seperti PRD-01). PENJUALAN dan HPP sebelum eliminasi. `AKUN:PERS_BAHAN` = bahan pabrik + pupuk/herbisida (selaras tb_awal 683 jt). `AKUN:IDLE` = pabrik + kebun (kebun nol). `AKUN:SALDO_LABA` tidak ditulis (TB menyimpan saldo pembuka, laba berjalan ada di akun laba rugi) | baris `AKUN:` |
| 11 | O.2: TB tidak seimbang menurut fungsi | TB akhir tidak diuji seimbang; hanya neraca laporan yang diuji | — |
| 12 | K-123a jam orang per pohon-hari | HK/ha/tahun × jam/HK ÷ pohon/ha ÷ 12 ÷ hari kalender bulan itu; jam tersedia hamparan memakai hari kerja | upah langsung per kohort, pool 1, 2, 7 kebun |
| 13 | K-23 target stok bibit Maret (K-03) | "Bulan berikut" Maret = volume jual bibit Maret | produksi bibit Maret, biaya per bibit Maret |
| 14 | Pos `L2.E4.UTIL_RATA` dan `L2.E3.FAKTOR_SERAP` di kunci_rinci | Ditulis sebagai pecahan (0,88), bukan persen | kunci_rinci |
| 15 | `L1.13.MODAL`, `L1.13.OCI*` | Modal tetap 40 M; tidak ada OCI (pengukuran kembali kosong) | pos ekuitas |

## 2. Syarat bagian P yang tidak terpenuhi

Tidak ada temuan. Masukan sudah ditetapkan penyusun workbook dan tidak saya ubah. Semua pembagi dijaga dan tidak dijaga yang disebut P(b) tidak nol pada hitungan ini (tidak ada pembagian nol). Pernyataan kebijakan tentang masukan terbukti pada hitungan: faktor serap pabrik < 1 hanya Februari (0,9533); utilisasi pengolahan log Maret 1,0173 dan satu shift tambahan dibuka; faktor serap kebun 1 di ketiga bulan (utilisasi 0,880 / 0,897 / 0,874); jam kurang kebun nol; utang PPh Februari negatif; cek transfer bibit nol.

## 3. Pos yang dilewati

Tidak ada. Semua pos POS-LAPORAN (41 × 3) dan POS-RINCI (40 id) dihitung. Baris `AKUN:` ditulis untuk akun neraca yang terhitung dan semua akun laba rugi di O.2 (termasuk yang bernilai nol).

## 4. Pemeriksaan sendiri (semua selisih tepat nol dalam pecahan)

aset = liabilitas + ekuitas tiap bulan; kas tidak langsung = kas langsung; kas awal + arus kas bersih = kas akhir; pool dasar = alokasi + menganggur, bagian mengikuti kegiatan habis teralokasi (pabrik dan kebun); SDM LANGSUNG = upah produk + upah kohort; mutasi populasi, biaya akumulasi, penyesuaian NW, kayu (m3 dan Rp), bahan pabrik dan kebun, barang jadi, ikutan, jalan menutup; neraca pembuka seimbang; tb_awal berjumlah nol dan selaras dengan saldo_awal per akun; id kunci dan rinci cocok dengan POS-LAPORAN/AKUN-TB/POS-RINCI.

## 5. Yang belum selesai / tidak teruji

- Skenario L1.17, valas, provisi, pajak tangguhan, uang muka, dan blok engine yang netral hanya dihitung pada nilai kosong (nol); rumusnya ada di skrip tetapi tidak teruji dengan angka tidak nol.
- Baris `AKUN:` untuk akun TB lapis 2 yang tidak dipakai (K18_*, K3_ lain, PENYISIHAN_PERS, UTANG_PLASMA, dll.) tidak ditulis.

## Revisi 11

Masukan dibaca langsung dari `masukan/` (tidak ada angka sisa umur di kode hitungan), tidak diubah. Kunci dan skrip sebelum revisi disimpan di `/home/claude/skenario_prd59/kunci/lama10/`. Perbandingan baris demi baris: `banding_lama.py`. Tidak ada berkas terlarang yang dibuka.

**K-nn yang diterapkan**
- K-17b: deplesi jalan dibagi sisa umur bulan itu (90 / 89 / 88). Rumus skrip sudah memakai isian per bulan; hanya teks `KUNCI.md` yang dulu menulis 90 tetap.
- K-34, K-134, O.2: akun baru `BIAYA_DISERAP` = minus (upah + energi + overhead kedua produk pabrik, upah + overhead ketiga kohort).
- K-17, K-81, K-95: hak ambil-atau-bayar bahan kosong. `K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN` nol dan tidak ditulis sebagai baris baru.

**Baris yang berubah (kunci baru dikurangi kunci lama; Januari nol)**

| Pos | Februari | Maret |
|---|---|---|
| Deplesi jalan, beban pokok, penyusutan total | +1.166.875 | +2.421.795 |
| Laba kotor, laba usaha, laba sebelum pajak | −1.166.875 | −2.421.795 |
| PPh bulan itu | −256.713 | −532.794 |
| Laba bersih, laba komprehensif | −910.163 | −1.889.000 |
| Saldo jalan, jumlah aset | −1.166.875 | −3.588.669 |
| Utang PPh, liabilitas modal kerja, jumlah liabilitas, PPh kumulatif | −256.712 | −789.507 |
| Saldo laba, ekuitas | −910.162 | −2.799.162 |

Selisih satu rupiah antarbaris berasal dari pembulatan. Akun `K3_DEPLESI`, `K3_ASET_ENGINE`, `PAJAK_KINI`, dan `UTANG_PPH` ikut berubah sebesar pos pasangannya. EBITDA, kas, arus kas, PPN, dan semua baris lain tetap sama.

**Akun baru (Januari / Februari / Maret)**
- `BIAYA_DISERAP`: −3.610.341.918 / −7.103.009.805 / −10.845.354.787.
- `SALDO_LABA`: −104.073.082.022 / −104.178.218.875 / −102.548.306.640. Dulu tidak ditulis. Sekarang ditulis karena REVISI-11 menyebut angkanya berubah dan O.2 meminta jumlah akun neraca nol, yang hanya terpenuhi dengan saldo laba akhir termasuk laba berjalan. Ini menggantikan tafsiran no. 10 bagian `SALDO_LABA` di atas.

**Kontrol TB (presisi penuh, diuji di `tulis.py`)**: jumlah akun neraca nol tiap bulan. Jumlah akun laba rugi = −1.202.032.022 / −1.293.035.615 / −2.663.123.380 = minus laba bersih kumulatif (1.202.032.022 / 1.307.168.875 / 2.677.256.640) + `IDLE` (0 / 14.133.260 / 14.133.260). Tafsiran no. 11 (TB tidak diuji seimbang) tidak berlaku lagi.

**Tafsiran berisiko**: hanya `SALDO_LABA` di atas.
