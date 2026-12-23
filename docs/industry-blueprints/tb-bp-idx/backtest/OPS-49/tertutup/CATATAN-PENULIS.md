# CATATAN PENULIS KEBIJAKAN: OPS-49 (engine E5 + E8)

**Bagian 1 sampai 7 ditulis untuk registry sebelum revisi 10; yang berubah ada di bagian "Revisi 10" di akhir berkas.**

Status: usulan. Boleh memuat potongan rumus. Ditulis dari kolom `rumus` registry paket, `masukan/` (dibaca, tidak diubah), dan `CATATAN-PAKET.md`. Dengan `cmp`: registry L1 identik dengan OPS-62; L2-E5 identik dengan OPS-43, 55, 62, 79; L2-E8 identik dengan OPS-50, 52, 54. L2-IF berbeda dan dibaca sendiri. Mesin hitung **tidak dijalankan**.

Pemeriksaan sendiri: `hitung_tangan.py` menghitung seluruh model dari `masukan/` tanpa membaca registry, lalu dibandingkan dengan keluaran mandor di `/tmp/s7/f/OPS-49`:
- pos laporan 123 dari 123 (41 × 3 bulan);
- POS-RINCI 681 dari 681 sel (40 pos);
- akun TB 423 dari 423 (141 akun × 3). HPP, K8_HPP, ELIMINASI, dan MAP tidak ada di keluaran mesin;
- seluruhnya 2.583 sel dibanding, 0 beda.

Toleransi: relatif 1e-9, minimal 1e-6 di perbandingan seluruh sel, dan 0,5 Rp untuk pos laporan, TB, dan pos rinci. `cek_angka.py` mencocokkan angka contoh di KEBIJAKAN.md dengan hitung tangan atau masukan; satu yang tidak ditemukan otomatis (nilai kini sewa 536.395.528,26) sudah diperiksa tangan.
Batas bukti: skrip ditulis orang yang sama yang membaca rumus, dan selesai **sebelum** kalimat kebijakan ditulis; bagiannya diambil dari skrip OPS-62 dan OPS-50. Ia membuktikan cara hitungnya cocok, bukan bahwa kalimatnya cukup bagi pembaca yang belum melihat rumus.

## 1. Dampak butir RUMUS-DICURIGAI yang belum diputuskan (1, 2, 5) di paket ini

Dihitung sebelum revisi 10 dengan `dampak_curiga.py` (skripnya dihapus saat revisi 10 karena andaiannya sudah menjadi rumus). Juta rupiah, Januari / Februari / Maret, sesudah perbaikan − sekarang.

**Butir 1, utang gaji kelompok langsung tercatat dua kali: HIDUP.** `L2.E8.UTANG_GAJI` 116,449 / 133,783 / 121,242 (saldo pembuka 25), di atas `L1.9.UTANG_GAJI[LANGSUNG]` 208,086 / 220,199 / 225,309. Di paket multi-engine ini lebih besar daripada porsinya: dasarnya gaji **seluruh** 150 orang LANGSUNG, tanpa `PORSI_BERSAMA` 55% dan tanpa `PORSI_PERAN` 46%.

| Pos kunci | Jan | Feb | Mar |
|---|---|---|---|
| L1.15.MK_LIAB | −116,449 | −133,783 | −121,242 |
| L1.15.TOTAL_LIAB | −116,449 | −133,783 | −25,000 |
| L1.15.KAS, L1.15.TOTAL_ASET, AKUN:KAS | −91,449 | −108,783 | 0 |
| L1.15.AK_OPERASI | −91,449 | −17,334 | +12,541 |
| L1.15.AK_PENDANAAN (tarikan revolver) | 0 | 0 | +96,242 |
| L1.15.ARUS_KAS_BERSIH | −91,449 | −17,334 | +108,783 |
| L1.15.EKUITAS, L1.13.SALDO_LABA (saldo pembuka dipindah) | +25 | +25 | +25 |

Kas Maret tidak berubah karena sudah di kas minimum; selisihnya pindah ke revolver (AKUN:UTANG_BANK kredit +96,242). Tabel menganggap saldo pembuka engine 25 juta dipindah ke saldo laba pembuka; bila data tidak disesuaikan, neraca berselisih 25 juta. 29 sel kunci berubah, belum termasuk `AKUN:K8_UTANG_GAJI` dan pos rinci `L2.E8.UTANG_GAJI` bila barisnya ikut dibuang. Laba rugi tidak berubah.

**Butir 2, uang muka kontrak tidak kena PPN: jalurnya hidup, dampaknya Rp 0 / 0 / 0.** Uang muka 300 juta diterima di Januari dari penjamin `perusahaan`, tetapi `L1.13.PORSI_KENA_PPN` nol untuk semua penjamin, jadi tidak ada sel kunci yang berubah. Bila porsinya 1, PPN keluaran Januari akan bertambah 33 juta. Memo menyebut OPS-49 di antara 8 paket yang berubah; di masukan ini yang berubah hanya baris dasar PPN, bukan PPN-nya.

**Butir 5, saldo pembuka aset pengembangan tidak diamortisasi: TIDAK HIDUP, Rp 0 / 0 / 0.** `PORSI_KAPITAL` dan `MASA_AMORT_PENGEMBANGAN` kosong dan saldo pembukanya nol.

Butir 4 (E5) juga hidup: saldo pembuka uang muka 40 juta tidak pernah diakui, sehingga `L2.E5.SALDO_MUKA` lebih saji 40 juta di tiap bulan sampai saldo itu diakui.

## 2. Keraguan atas rumus (lima terpenting di atas; kebijakan menggambarkan apa adanya)

1. **Dua jenis honor dokter lewat dua jalur berbeda.** Jasa visite E5 masuk `L2.E5.UPAH_VARIABEL`, lalu `L1.9.UPAH_HARIAN[LANGSUNG]`, lalu dibagi 45 : 55, diindeks **upah**, dan menjadi utang gaji. Jasa medis E8 masuk `L2.E8.BIAYA_SUBKON`, diindeks **inflasi**, dan menjadi akrual serta utang lain-lain. Akibatnya 55% jasa visite (177,6 / 126,2 / 214,6 juta) dipikul E8, dan 63,5 / 55,7 / 66,9 juta di antaranya tampil sebagai "beban tenaga menganggur", padahal itu honor per visite. Total laba tidak berubah; beban pokok per engine, per kamar, dan per lini berubah. (Perluasan celah 2 CATATAN-PAKET.)
2. **Honor dokter diindeks walau tarifnya tidak.** Keduanya didefinisikan sebagai porsi dari tarif bulan itu, tetapi dikalikan indeks lagi. Jasa medis lebih tinggi 6,2 / 8,6 / 20,9 juta daripada porsi tarifnya; jasa visite 0 / 8,8 / 15,0 juta. Porsi efektif merambat naik di atas yang diisi.
3. **PPN masukan yang tidak dapat dikreditkan hilang dari biaya.** `PORSI_PPN_MASUKAN` nol, tetapi tidak ada baris yang menambahkan PPN ke harga bahan, jasa, dan aset atau ke utang usaha. Bila seluruh pembelian memang kena 11%, biaya dan utang kurang saji sekitar 522 / 552 / 593 juta per bulan (bahan + non-bahan, belum termasuk PPN CT scan). Hanya benar bila isian harga sudah memuat PPN; K-01 menyebut harga tanpa PPN. Perlu keputusan pemilik; berlaku untuk semua klien dengan penjualan bebas PPN.
4. **Aset kontrak E5 tidak dikurangkan dari dasar piutang; E8 dikurangkan.** `L2.E5.IF_DASAR_PIUTANG` tidak memuat kenaikan `ASET_KONTRAK`, `L2.E8.TAGIHAN` memuatnya. Untuk penjamin yang sama, hari rawat yang belum bernota menjadi aset kontrak **dan** ikut piutang. Aset kontrak E5 249,5 / 189,7 / 291,4 juta.
5. **Jumlah orang langsung tidak dibagi per engine.** Tenaga menganggur E8 dihitung dari 55% biaya SDM, padahal jam E8 hanya dari 46% orang. `CEK_HC_PERAN` −81 orang tiap bulan. Perawat intensif dibayar per jam (`BASIS_UPAH=JAM`) di samping gaji bulanan 150 orang. (Celah 3 CATATAN-PAKET.)
6. Klaim ditolak **atau pending** langsung mengurangi pendapatan secara permanen. Porsi yang akhirnya cair tidak punya jalan kembali, dan piutang tetap dicadangkan CKPN di atasnya.
7. Hari rawat = admisi × lama rawat seluruhnya di bulan admisi; pasien yang menginap melewati akhir bulan tidak dibagi. Penolakan karena penuh dikurangkan pro rata dalam hari, bukan kasus.
8. Jasa medis dibayar juga atas layanan tanpa tagihan (`VOL_KERJA_P`): 5,1 / 4,3 / 6,0 juta di rawat jalan.
9. Satu porsi 45 : 55 untuk semua biaya bersama: 45% penyusutan CT scan dan alat medis dipikul bangsal.

## 3. Celah registry baru

- **Selisih klaim tidak mengikuti skenario harga.** `L3.OPS49.GAP_TARIF` dan `SELISIH_KLAIM_LAYANAN` memakai tarif sebelum `SKEN_HARGA`, sedangkan pendapatan kotor memakai tarif sesudahnya. Bila tarif rumah sakit naik 10%, pendapatan neto BPJS ikut naik 10% walaupun tarif paketnya tetap. Tidak berdampak di masukan ini.
- **`L3.OPS49.JASA_MEDIS_TOTAL` mencampur dua dasar.** Suku E8 (`BIAYA_SUBKON`) sudah diindeks, suku E5 (`VOL_LAYANAN_Q × TARIF_BORONG_Q`) belum. Februari dan Maret kurang 8,8 dan 15,0 juta dari yang dibebankan. Memo.
- Celah 4 CATATAN-PAKET (`BEBAN_OBAT_BMHP` dan `PERSEDIAAN_OBAT` hanya bahan E8) **masih berlaku** di keluaran mesin sekarang; O.3 memberi peringatan. Celah 1 (anggota hantu dimensi `o`) sudah tertutup: `hasil.csv` tidak memuat sel berindeks `o` atau `w`.
- `L3.OPS49.MARGIN_LAYANAN` tidak memuat beban menganggur, jadi tidak menyambung ke laba kotor (2.895 lawan 2.485 juta di Januari). Memo.
- Pemakaian bahan kedua engine tanpa akun beban di TB (`PAKAI_RP` berakun persediaan). Sifat umum E5 dan E8, sudah dikenal; O.2 menyebut kontrolnya.

## 4. Kebijakan lapis umum yang diubah (†)

K-01, K-03 sampai K-09, K-40 sampai K-45, K-50, K-52, K-54 sampai K-58, K-61 sampai K-68, K-71, K-72, K-80 sampai K-86, K-90 sampai K-96, K-100 sampai K-104. Banyak † hanya berarti angka masukan ditambahkan. Yang **perlakuannya** berbeda dari kerangka: K-41 (dari kedua engine), K-52 (jasa visite), K-56 dan K-96 (utang gaji engine), K-66 (jasa medis ikut akrual), K-80 dan K-90 (dasar E5 dan E8 berbeda), K-81 (dasar pembelian tetap berisi walau PPN nol), K-83 (beban kini negatif), K-82/84/85/95/96/102 (saldo bertanda).
Tanpa perubahan arti (K-02, K-51, K-53, K-60, K-70, K-87): isinya disalin dari OPS-62 ke `bagian_FN.md`; skrip perakit tidak membaca paket lain.

## 5. Mutasi (`MUTASI.csv`, 26 baris)

`lama` ada di rumus tiap `id`; rumus hasil terbaca parser. `bukti_mutasi.py` meniru tiap mutasi di hitung tangan: 26 dari 26 mengubah pos kunci. Uji dengan mesin adalah bagian mandor.
- Tidak mengubah pos laporan (tertangkap TB dan pos rinci): `kapasitas kamar lupa tempat tidur tutup`, `faktor serap layanan memakai utilisasi tertagih`, `porsi terserap memakai jam tersedia tanpa lembur`.
- Tidak mengubah pos rinci: `dasar piutang kamar tidak dikurangi uang muka diperhitungkan`.
- Tidak ada mutasi yang hanya tertangkap kunci rinci. Mutasi PPN tidak dibuat karena PPN nol.
- Tarif pool kedua engine diuji. Kedua engine tidak punya blok shift.

## 6. Cabang tak teruji oleh masukan ini

E5: minimum tagihan; pungutan titipan; deposit dipotong; upah borongan per kamar; hari tutup; blok konsesi, insentif, sewa garis lurus, properti, konten; uang muka yang masanya habis di horizon; kamar yang penuh selain intensif Maret; tarif paket di atas tarif rumah sakit (batas nol).

E8: perjalanan dinas dan penagihan ulang; kapitalisasi pengembangan; liabilitas kontrak yang tersisa di akhir bulan (pendapatan lebih kecil dari uang muka); dasar tagihan negatif; porsi terserap terpotong 1 (tertinggi 0,688); peran penentu selain dokter. Faktor serap **teruji** di kedua sisi.

Kedua engine: penjualan internal; porsi bersama yang tidak berjumlah 1; pool dengan jumlah basis nol; batas nol jumlah dibeli.

Lapis umum: seluruh rantai PPN (porsi nol); revolver yang dilunasi, berbunga, atau dibatasi plafon (baru ditarik Maret); PPh tahun berjalan nol; rugi fiskal awal; pembayaran bonus; sisa masa saldo awal biaya dibayar di muka; aset habis umur di horizon; sewa bertujuan JUAL atau UMUM; ongkos kirim; setoran modal; pencairan pinjaman; uang muka lapis umum; talangan; valas; derivatif; kas dibatasi; PPh final; skenario; jumlah orang khusus. PPh lebih bayar dan beban pajak kini negatif **teruji** di Februari.

## 7. Berkas dan yang belum selesai

`bangun_kebijakan.py` merakit `../KEBIJAKAN.md` dari `bagian_AE.md`, `bagian_FN.md`, `bagian_OP.md`. Lainnya: `hitung_tangan.py`, `cek_angka.py`, `periksa_penulis.py`, `buat_pos_rinci.py`, `buat_mutasi.py`, `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md`.
Tidak ada yang tersisa untuk peran penulis. Kunci hitung tangan (penyusun kunci) dan uji mutasi dengan mesin (mandor) belum dibuat.

## Revisi 10

Registry direvisi (`kerja/REVISI-10.md`). Dibandingkan sendiri: hanya `registry-L2-E8.csv` yang rumusnya berubah untuk paket ini; L1 dan L2-E5 sama dengan versi sebelumnya.

**K-nn yang berubah:** K-134 dihapus. K-56, K-96, K-155 (utang gaji engine hilang); K-80, K-116, K-155 (uang muka kontrak masuk dasar PPN); K-115 (sisa masa saldo pembuka pengembangan, bagian penagihan ulang); K-71 (angka saja). O.1: `L2.E8.UTANG_GAJI` diganti `L2.E8.IF_DASAR_PPN`. O.2: `K8_HPP` berisi bahan E8, `KAPITALISASI_BIAYA` baru (nol), `K8_UTANG_GAJI` hilang, kalimat kontrol TB. P(b): satu pembagi berpenjaga.

**Nasib butir curiga:** butir 1 dan 2 (bagian 1) sudah diperbaiki; perubahan mesin sama dengan andaian yang dihitung di bagian 1. Butir 5 kini punya isian sisa masa, tidak hidup di sini. Keraguan 1 sampai 9 di bagian 2 tetap berlaku.

**Pemeriksaan** (`hitung_tangan.py` diperbarui, lawan `/tmp/s7/f/OPS-49` sesudah revisi): pos laporan 123 dari 123; pos rinci 690 dari 690 sel (40 pos); akun TB 426 dari 426 (142 akun × 3); seluruhnya 2.592 sel, 0 beda.

**Mutasi:** 28 baris. Dihapus: `utang gaji engine tanpa upah harian`. Ditambah: utang gaji dicatat lagi di engine; uang muka kontrak tidak masuk dasar PPN; biaya bahan layanan memakai harga beli. `bukti_mutasi.py`: 28 dari 28 mengubah pos kunci; belum diuji dengan mesin.
- Mutasi dasar PPN **hanya** tertangkap kunci rinci, satu sel (perusahaan, Januari), karena porsi kena PPN nol.
- Tidak bisa dimutasi di paket ini karena bloknya kosong: `PDPT_TAGIH_DINAS`, `POOL_SDM_TL`, `POOL_STAF`, `KAPITAL_SDM_TL`, `KAPITAL_STAF`, `KAPITAL_PENGEMBANGAN`, `AMORT_PENGEMBANGAN`, `PENGEMBANGAN_AWAL_LEPAS`, `PENGEMBANGAN_AWAL_SISA`. Mutasinya tidak akan mengubah angka apa pun.

**Keraguan baru:**
1. `K8_HPP` bernama "Beban pokok jasa – per lini jasa" tetapi hanya memuat bahan. Pembaca TB bisa mengira itu seluruh beban pokok E8. O.2 memberi peringatan.
2. Perlakuan bahan kedua engine di TB kini berbeda: E8 punya akun beban, E5 belum (menunggu R-b07). Kontrol TB masih menyisakan pemakaian bahan bangsal.
3. Sisa masa saldo pembuka pengembangan yang kosong berarti saldo itu tidak pernah diamortisasi, tanpa cek yang memberi tahu pemakai.

**Tidak disentuh** (milik pihak lain): `../MUTASI.csv`, kunci, `KUNCI.md`, `SELISIH.md`, `CATATAN-PENYUSUN.md`, `CATATAN-PAKET.md`, `keluaran/`. Semuanya masih versi sebelum revisi.

## Revisi 11

Jenis `tb` (`kerja/REVISI-11.md` R-b06; `kerja/REVISI-11b.md` R-b07 dan R-b11). KEBIJAKAN lama: `KEBIJAKAN-sebelum-revisi11.md`.

**Yang berubah:** K-17 (batas utang kontraktor dan akun bunga dikapitalisasi, laten), K-27 (pemakaian bahan ke akun `HPP`). O.1 tetap. O.2: `HPP` berisi pemakaian bahan, `KAPITALISASI_BUNGA` baru (nol), kalimat kontrol TB. K-24 diperiksa: hanya memuat satuan, jadi tidak diubah.

**Rakitan:** `bangun_kebijakan.py` hanya membaca berkas paket ini; hasil gabungan potongan lama sama byte demi byte dengan KEBIJAKAN lama sebelum disunting. Tidak perlu pembekuan.

**Pemeriksaan** (lawan `/tmp/s7/f/OPS-49`, mesin tidak dijalankan):
- `periksa_rev11.py`: semua cocok. 8.616 sel `hasil.csv` lama dan 426 sel TB lama sama. `HPP` cocok 3 dari 3 bulan lewat dua cara (pemakaian × harga rata-rata; saldo pembuka + pembelian − saldo akhir). Akun neraca nol dan akun laba rugi = − laba kumulatif + `IDLE` + `K8_BENCH`, 3 dari 3.
- `hitung_tangan.py` diperbarui: pos laporan 123 dari 123; pos rinci 690 dari 690 sel; akun TB 432 dari 432 (144 akun × 3); 0 beda.

**Mutasi:** 29 baris. Ditambah satu: biaya bahan bangsal per kamar memakai harga beli (mengubah akun `HPP` di Maret). Tidak ada yang diganti. `bukti_mutasi.py`: 29 dari 29 mengubah pos kunci; belum diuji dengan mesin. Semua `lama` terpasang tepat satu kali. `KAPITALISASI_BUNGA` dan batas utang kontraktor tidak bisa dimutasi di sini karena selalu nol.

**Nasib keraguan lama:** butir terakhir di bagian 3 (bahan tanpa akun beban) dan keraguan baru 2 di "Revisi 10" selesai: kedua engine kini punya akun beban bahan.

**Keraguan baru:**
1. Akun `HPP` bernama "Beban pokok penjualan – per produk" tetapi hanya memuat bahan. Pembaca TB bisa mengira itu seluruh beban pokok; paket ini kini punya dua akun semacam itu, `HPP` dan `K8_HPP`. O.2 memberi peringatan.
2. `IDLE` dan `K8_BENCH` masih tanpa akun lawan, jadi jumlah akun laba rugi TB belum sama dengan laba. Menunggu keputusan pemilik (REVISI-11b bagian 5).
3. Batas baru utang kontraktor (E5) hanya melihat tagihan bulan itu: di bulan tanpa tagihan utangnya menjadi nol walaupun hari bayarnya lebih dari sebulan. Laten di paket ini.
