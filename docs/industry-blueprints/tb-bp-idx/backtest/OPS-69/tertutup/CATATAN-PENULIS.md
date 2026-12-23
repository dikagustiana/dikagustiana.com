# CATATAN PENULIS KEBIJAKAN: OPS-69 (E5 stasiun + E10 platform)

Status: usulan. Penulis membaca rumus registry, `mesin/MESIN.md`, `CATATAN-PAKET.md`, dan keluaran mesin lama `/tmp/o69/` (paket sama, sesudah pencabutan pengganjal Des 2026; jumlah aset Januari 145.698.901.331 sama dengan CATATAN-PAKET). Mesin hitung tidak dijalankan. Tidak membuka `spec56.json`, `spec-induk.json`, `scan.json`, atau `larangan.txt`. `masukan/` tidak diubah. Penyusun kunci tidak membaca berkas ini.

## 0. Bukti kebijakan cukup

`hitung.py` menghitung dengan tangan **dari kalimat kebijakan** (bagian B sampai E, dan simpul lapis umum yang dipengaruhi engine), memakai `masukan/` apa adanya, lalu membandingkannya dengan `/tmp/o69/hasil.csv`. Hasil: **169 baris pemeriksaan, semua cocok** (toleransi 0,01 Rp) di tiga bulan.
- E5: kapasitas, ditagih, pendapatan neto per tipe × kanal dan per kanal, uang muka (kohort) dan saldonya, uang jaminan, aset kontrak, dasar piutang dan dasar PPN, penjualan internal, energi, sepuluh nilai pool, faktor serap, beban menganggur, overhead dan beban pokok per tipe, amortisasi dan saldo hak, akresi dan liabilitas konsesi, bagi hasil dan utangnya, amortisasi, penurunan nilai, dan saldo konten, beban pokok E5, overhead tunai E5.
- E10: per paket semua pos K-211 sampai K-224 (termasuk bundel, aktivasi, kedaluwarsa, SLA, pungutan), perangkat (beli, harga rata-rata, beban pokok, saldo, pengadaan, penyusutan), amortisasi perangkat lunak, sewa transponder, dukungan, biaya pasokan, delapan pool, utilisasi, faktor serap, beban menganggur, overhead dan beban pokok per paket, provisi garansi, beban pokok E10.
- Lapis umum: biaya SDM lima kelompok, pendapatan bersih dan beban pokok sesudah eliminasi, pembelian engine, overhead tunai, beban penjualan engine, dasar pembelian non-bahan, PPN masukan, PPN keluaran, piutang empat kanal, utang bahan, utang lain-lain, akrual, aset dan liabilitas operasi lain, aset tetap engine, arus kas investasi, penyusutan total, beban keuangan bersih, pendapatan (beban) lain-lain, dan biaya bersama diserap.

Lapis umum lain (pajak, kas, revolver, neraca) memakai kalimat yang sama dengan OPS-73/OPS-67; L1 kedua paket identik (diff kosong), dan E10 identik dengan OPS-73, E5 identik dengan OPS-40.

`bukti_mutasi.py`: 25 mutasi, masing-masing `lama` muncul tepat sekali di rumus dan mengubah angka sel yang dimutasi di paling sedikit satu bulan pada masukan ini (selisih dihitung dari keluaran mesin lama; mesin tidak dijalankan dengan rumus termutasi).

## 1. Keraguan dan kemungkinan celah registry

1. **Okupansi total E5 menjumlah lurus detik dan paket** (satuan berbeda). Faktor serap E5 praktis hanya mengikuti detik iklan; paket lisensi (24 paket lawan ±250 ribu detik) tidak berpengaruh. Pool berbasis "unit terjual" (air, kepatuhan dan mutu, serta tarif air) juga hampir seluruhnya jatuh ke detik iklan. Wajar menurut rumus, tetapi tidak bermakna secara bisnis. K-21, K-29.
2. **Penambahan hak frekuensi dari kewajiban konsesi tampil sebagai belanja aset di arus kas investasi** (1,2 M Januari) walaupun belum dibayar. Lawannya kenaikan liabilitas konsesi menaikkan arus kas operasi dengan jumlah sama; pembayaran Maret (1,2 M) mengurangi arus kas operasi. Kas akhir benar, tetapi klasifikasi investasi lawan operasi meragukan (pembayaran hak lazimnya investasi atau pendanaan). K-25, K-103.
3. **Pustaka konten diperlakukan sebagai aset modal kerja.** Akibatnya: kapitalisasi konten keluar di arus kas operasi; amortisasi dan penurunan nilai konten (±6 M per bulan) **tidak** masuk penyusutan total dan EBITDA; kapitalisasi dikenai PPN masukan tetapi tidak menimbulkan utang (dianggap dibayar tunai penuh). Kebijakan menulisnya apa adanya (K-28a, K-95, K-101).
4. **Royalti dan bagi hasil dihitung dari pendapatan neto E5 sebelum eliminasi**, termasuk 25% lisensi yang dipasok ke platform sendiri (royalti atas penjualan internal). Sejalan dengan celah 5 CATATAN-PAKET (komisi lapis umum sebelum eliminasi). K-25b, K-242.
5. **Saldo pembuka pendapatan diterima di muka E5 (900 jt) tidak pernah diperhitungkan** (GARIS_LURUS mode kohort mengabaikan penerimaan sebelum horizon). Saldo itu terbawa tetap sepanjang horizon. Secara bisnis seharusnya dirilis menjadi pengurang tagihan. K-18.
6. **Penyusutan perangkat dipasang = nilai buku bulan lalu ÷ sisa umur tetap (60)**, padahal sisa umur tidak berkurang setiap bulan. Hasilnya saldo menurun, bukan garis lurus. Sama untuk amortisasi perangkat lunak (saldo ÷ umur manfaat tetap). K-228, K-229c.
7. **Sewa transponder di blok "biaya per pemakaian"** (sifat VAR) diisi lapis khusus sebagai total ÷ pelanggan ditagih, lalu dikali lagi dengan pelanggan ditagih. Nilainya tetap per bulan, tetapi bagian variabel beban pokok per paket memperlakukannya sebagai variabel (memo). Bila pelanggan ditagih suatu paket nol, sewanya hilang (dijaga ke nol), bukan menjadi beban menganggur. K-229.
8. **Pungutan regulator berdasar pendapatan kotor** sebelum diskon dan realisasi bundel, termasuk pendapatan perangkat hasil alokasi dan kedaluwarsa. Garansi berdasar pendapatan perangkat hasil alokasi, bukan harga ditagih. Keduanya ditulis apa adanya (K-224, K-229d).
9. **Akun TB:** akun laba rugi kumulatif tahun berjalan; tidak ada akun eliminasi (pendapatan lisensi internal tetap di `PENJUALAN`, biaya pasokan tetap di `K14_HPP_PASOKAN`); beban menganggur dicatat di `IDLE` di samping akun sifat biaya (terhitung dua kali di TB). Ditulis di O.3. Pelajaran PRD-72 (`AKUN:POTONGAN`): di paket ini potongan E5 dan diskon E10 ke akun berbeda (`POTONGAN` lawan `K14_POT_DISKON`).
10. **Dimensi `o`, `t`, `w`, `g` dipakai kedua engine dengan arti berbeda.** `PORSI_TRANSPONDER[o]` (tanpa `masuk_ke`) dibaca di E10 lewat rujukan dari `PAKAI_TRANSPONDER`; nilai mesin cocok dengan tafsiran itu.
11. **Celah CATATAN-PAKET yang tetap:** 2 (`F_UTANG_PAJAK` = `F_UTANG_HAK_SIAR` = utang lain-lain), 3 (`VOL_DISTRIBUSI` dua arti; susut jaringan tidak bermakna), 4 (`TAYANG_SESUAI_ORDER` berumus porsi ditolak; `CEK_DETIK_TAYANG` bersatuan Rp), 5 (komisi lapis umum sebelum eliminasi; komisi kosong di masukan ini). Semuanya hanya memo di bagian O.
12. **Isian yang diuji KOSONG** (sisa penayangan, nilai terpulihkan, sisa bulan, sisa lalu lintas, batas atas jenjang): mengisi 0 tidak sama dengan kosong (penurunan nilai sampai nol; bagi nol). Ditulis di P(a). Penyusun kunci memakai masukan apa adanya, jadi tidak berpengaruh pada kunci ini.
13. **Pembagi tanpa penjaga yang masih ada:** okupansi normal E5, jumlah jam orang E5, masa uang muka, sisa masa izin dan sisa penayangan bila diisi, umur pelanggan (semua paket), SSP perangkat + berulang (semua paket × perangkat), sisa umur perangkat, umur manfaat perangkat lunak, jam operasi + jam fase, utilisasi normal E10. Semuanya tidak nol di masukan ini.

## 2. Kalimat lapis umum yang diubah

32 nomor bertanda †: K-01, K-06, K-07, K-08, K-09, K-40, K-41, K-44, K-45, K-50, K-52, K-56, K-58, K-62, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-92, K-93, K-94, K-95, K-96, K-100, K-101, K-102, K-103.
- **K-82, K-84, K-85, K-95, K-96, K-102:** saldo PPN dan PPh bertanda di liabilitas; pajak tangguhan bertanda di aset (L1 identik dengan OPS-40/OPS-73).
- **K-80, K-81, K-90, K-91, K-92:** dasar PPN dan piutang per engine (uang muka E5, tagihan + kas prabayar E10), eliminasi internal, pembelian engine bersih (perangkat + pasokan − internal), dasar PPN masukan engine (kapitalisasi konten, perangkat dipasang).
- **K-100 sampai K-103:** akresi liabilitas konsesi di beban keuangan; uang jaminan dipotong di lain-lain; amortisasi hak, perangkat lunak, dan perangkat di penyusutan total (konten tidak); aset tetap engine; penambahan hak dan perangkat dipasang di investasi.
- **K-52, K-56, K-58, K-50, K-62:** upah harian hanya dari E5 (nol karena basis BULANAN); pembagian biaya bersama ke kedua engine.
- **K-45, K-65:** rujukan amortisasi biaya dibayar di muka K-65; sisa masa saldo pembuka.
- **Tidak diubah:** K-02 sampai K-05, K-42, K-43, K-51, K-53 sampai K-55, K-57, K-60, K-61, K-63, K-64, K-67, K-68, K-70 sampai K-72, K-83, K-86, K-87, K-104.

## 3. Blok engine

- **Shift tambahan:** tidak ada di E5 maupun E10 (K-22a).
- **Tarif pool mengikuti kegiatan:** ada di kedua engine dan semuanya diisi: E5 pool 4 (listrik pemancar, per jam alat), pool 5 (air, per unit terjual), pool 6 (pemeliharaan peralatan, per jam alat); E10 pool 5 (pusat data, per jam server) dan pool 7 (pemeliharaan platform, per pelanggan ditagih).

## 4. Cabang tak teruji oleh masukan ini

- **E5:** permintaan melebihi kapasitas (terjual pro rata dan ditolak; semua bulan di bawah kapasitas); pool tanpa basis ke beban menganggur; layanan tambahan, bahan (pembelian, harga rata-rata tidak nol), upah harian dan borongan (basis JAM/BORONG); pungutan, sewa garis lurus, insentif, properti investasi; konstruksi, piutang konsesi, provisi pemeliharaan, kompensasi, denda, biaya pembayaran, bunga dikapitalisasi; amortisasi menurut lalu lintas; batas `MIN(1; ...)` amortisasi konten (penayangan > sisa); judul dengan sisa penayangan kosong (konten dalam proses); penurunan nilai bernilai nol karena nilai terpulihkan di atas saldo; okupansi total di atas normal sampai batas 1 hanya Januari dan Maret (faktor 1), di bawah normal Februari (diuji).
- **E10:** kompensasi tarif, lisensi dan pemeliharaan; fase teknologi (kapitalisasi, beban riset, rilis); porsi penjualan internal E10; batas atas dan bawah jenjang; kas prabayar terpotong nol; pembelian perangkat terpotong nol; aset bundel negatif; kapasitas segmen kosong; segmen lebih dari satu (penentu); paket tanpa pelanggan (pemakaian transponder dijaga nol).
- **Lapis umum:** penarikan dan pelunasan rekening koran (kas selalu di atas kas minimum); pembayaran bonus (bulan 12); valas pinjaman, sewa, dan kas; derivatif; PPh final; komisi, pengiriman, listing, uang muka lapis umum (kosong); PPN lebih bayar dan PPh lebih bayar (saldo bertanda negatif).

## 5. Mutasi yang hanya tertangkap kunci rinci (perkiraan)

Semua 25 mutasi mengubah sel yang mengalir ke laba rugi, neraca, atau arus kas, kecuali yang efeknya bisa saling menutup:
- `faktor serap E5 tanpa batas atas 1`: di Januari dan Maret faktor menjadi > 1, sehingga beban menganggur E5 negatif dan overhead tipe naik dengan jumlah yang sama; beban pokok E5 total **tidak berubah**. Hanya tertangkap lewat `L2.E5.FAKTOR_SERAP`, `L2.E5.IDLE`, `L2.E5.OVH_T`, `L2.E5.HPP_T` (POS-RINCI).
- `tarif air dikali jam alat bukan unit terjual`: mengubah jumlah pool tunai, jadi beban pokok, akrual, PPN, dan utang ikut berubah (laporan).
- `minimum kontrak lisensi diabaikan`: hanya Februari (16 lawan 17 paket), tertangkap di pendapatan dan `L2.E5.TAGIH`.
- `amortisasi hak tanpa penambahan bulan itu`: hanya Januari (12,5 jt), tertangkap di beban pokok dan `L2.E5.AMORT_HAK`; saldo hak Februari dan Maret ikut berubah.
- `penurunan nilai konten tanpa dikurangi amortisasi bulan itu`: hanya Maret.

## Revisi 10 (22 Des 2026)

**Yang mengenai paket ini:** hanya R-b10 (E10). Baris baru `L2.E10.KAPITAL_PENGURANG` = `L2.E10.KAPITAL_TOTAL`, dicatat ke akun `KAPITALISASI_BIAYA`; `L2.E10.POOL_SDM_OPS` kini dikurangi baris itu, bukan `KAPITAL_TOTAL` langsung. Nilainya sama. Registry paket dibandingkan dengan versi sebelum revisi: hanya dua baris itu dan satu akun yang berbeda. Masukan tidak berubah.

**Yang berubah di dokumen:** K-229b (butir 5 baru, butir 5 lama menjadi butir 6, kalimat TB), rujukan pool 1 di K-231, dan bagian O.3 (akun baru dan pengecualian tanda).

**Pemeriksaan:**
- `periksa_rev10.py`: 7.416 dari 7.416 sel lama sama persis (termasuk pos laporan 123, akun TB 477, pos rinci 468); sel baru hanya satu baris dan satu akun untuk tiga bulan, semuanya nol.
- `hitung.py` dan `bukti_mutasi.py` dijalankan ulang atas keluaran sesudah revisi: 169 baris hitung tangan cocok, dan 25 dari 25 mutasi masih mengubah angka.
- Hitung tangan penuh tidak diulang, sesuai arahan mandor, karena tidak ada angka yang berubah.

**Rakitan:** sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan `KEBIJAKAN.md`. Skrip hanya membaca `tertutup/` paket ini; OPS-73 disebut di keterangannya sebagai pola, tidak dibaca. Jadi tidak ada bahan yang perlu dibekukan.

**Mutasi:** 25 mutasi lama tetap terpasang tepat sekali dan tidak ada yang diganti, sebab tidak satu pun menyentuh `POOL_SDM_OPS`. Mutasi atas baris baru tidak ditambahkan: di masukan ini kapitalisasi nol, jadi menghapus pengurang atau akunnya tidak mengubah angka. Cabang itu diuji di OPS-73.

**Keraguan baru (keduanya diam di masukan ini):**
1. **Cabang tidak teruji.** Bila jam fase dan porsi kapitalisasi diisi, akun baru dan penambahan aset perlu diperiksa di paket ini sendiri.
2. **`K14_BEBAN_RD` belum punya akun lawan.** Kapitalisasi kini punya pengurang beban di TB, beban riset belum. Bila fase riset hidup, biaya yang sama tercatat di akun gaji dan di `K14_BEBAN_RD`. Laporan tidak kena; hanya jumlah akun laba rugi TB.

## Revisi 11 (22 Des 2026)

**Yang mengenai paket ini:** R-b06, R-b07, dan R-b11 (E5). Jenis paket `kalimat`: tidak ada angka lama yang berubah. Masukan tidak berubah.
- R-b06: `L2.E5.UTANG_KONTRAKTOR` dibatasi saldo awal + tagihan bulan itu.
- R-b07: `L2.E5.BIAYA_BAHAN_T` dan `BIAYA_BAHAN_Q` kini berakun `HPP`.
- R-b11: `L2.E5.BUNGA_KAPITAL` kini berakun `KAPITALISASI_BUNGA`.

**Yang berubah di dokumen:** K-24 (satu kalimat TB), K-25c, dan bagian O.3 (dua akun baru, pengecualian tanda, `BUNGA_BANK` bruto, kontrol TB). Kalimat lama "jumlah akun TB laba rugi tidak sama dengan laba bersih" diganti kontrol yang menyebut `IDLE`. K-25, K-37, K-96, K-100, dan bagian P diperiksa dan tetap benar. POS-RINCI tidak berubah.

**Pemeriksaan (`tertutup/periksa_rev11.py`):** 7.422 dari 7.422 sel lama sama; sel baru hanya kedua akun itu, enam sel, semuanya nol. `HPP`, `KAPITALISASI_BUNGA`, dan utang kontraktor menurut kebijakan: 9 dari 9 cocok (nol). Jumlah akun neraca nol; sisa akun laba rugi sama dengan `IDLE` di tiga bulan. `hitung.py` dijalankan ulang: 169 baris cocok; pembandingnya keluaran lama `/tmp/o69/`.

**Mutasi:** 25 dari 25 terpasang tepat sekali; tidak ada yang diganti. Mutasi atas rumus yang direvisi tidak ditambahkan karena nilainya nol.

**Rakitan:** sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan `KEBIJAKAN.md`. Skrip hanya membaca `tertutup/` paket ini, jadi tidak ada yang perlu dibekukan.

**Keraguan baru:** tidak ada atas rumus. Ketiga cabang E5 di atas tidak teruji di paket ini. Akun `K14_HPP_KARTU` tetap tidak dikeluarkan mesin, seperti dicatat di `SELISIH.md`.
