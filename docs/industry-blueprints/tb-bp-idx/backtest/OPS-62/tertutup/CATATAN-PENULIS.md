# CATATAN PENULIS KEBIJAKAN: OPS-62 (engine E5 + E6)

Status: usulan. Ditulis dari kolom `rumus` registry paket, `masukan/` (dibaca, tidak diubah), dan `CATATAN-PAKET.md`. Dengan `cmp`: registry L1 identik dengan OPS-37, 38, 39, 43, 44, 55, PRD-77; L2-E5 identik dengan OPS-43, OPS-55, PRD-77; L2-E6 identik dengan OPS-37, 38, 39, 44. L2-IF berbeda (komposisi engine) dan dibaca sendiri. Mesin hitung **tidak dijalankan**.

Pemeriksaan sendiri: `hitung_tangan.py` menghitung seluruh model dengan pecahan eksak dari `masukan/`, tanpa membaca registry, lalu dibandingkan dengan keluaran mesin yang **sudah** dibuat mandor di `/tmp/s7/f/OPS-62`:
- pos laporan 123 dari 123 (41 × 3 bulan);
- POS-RINCI 306 dari 306 sel (39 pos; sama dengan jumlah sel mesin untuk id itu);
- akun TB 438 dari 438 (146 akun × 3 bulan). ELIMINASI, MAP, dan HPP tidak ada di keluaran mesin;
- seluruhnya 1.550 sel dibanding, 0 beda.

Toleransi: relatif 1e-9, minimal 1e-6 untuk pos rinci dan 0,5 Rp untuk pos laporan dan TB. Batas bukti: skrip ditulis orang yang sama yang membaca rumus, dan lapis umumnya diambil dari skrip OPS-43. Ia membuktikan cara hitungnya cocok, bukan bahwa kalimatnya cukup bagi pembaca yang belum melihat rumus.

## 1. Keraguan atas rumus (lima terpenting di atas; kebijakan menggambarkan apa adanya)

1. **Trip dihitung dari ton ditagih, bukan ton terolah.** `L3.OPS62.TRIP_ANGKUT` memakai `L2.E5.TAGIH`. Di Februari minimum tagih (6.500) melebihi ton terolah (5.940), jadi 560 ton yang tidak ada ikut diangkut: 45,5 trip truk umum, dengan BBM, uang jalan, premi, vendor, dan utilisasi armada ikut naik (beban menganggur E6 jadi lebih kecil). Yang wajar: `TERJUAL`.
2. **Penyusutan truk yang sudah dilepas tetap berjalan.** `L2.E6.PENY_UNIT_BUKA` memakai cicilan saldo pembuka semula. Maret: satu dari 18 truk umum dilepas dengan nilai buku 350 juta, cicilan tetap 90 juta (seharusnya 85 juta bila truk itu berhenti disusutkan). Bila nilai buku habis lebih cepat, batas "paling banyak" yang menghentikannya. Sudah digambarkan juga di OPS-38 K-28a. **Selesai di revisi 10 (R-a16); lihat bagian 7.**
3. **Satu porsi biaya bersama untuk semua jenis biaya** (celah 3 CATATAN-PAKET). Armada memikul 45% penyusutan sel dan insinerator (312 juta di Januari). Total beban pokok tidak berubah selama porsi berjumlah 1, tetapi beban menganggur berubah: faktor serap armada dikenakan pada penyusutan fasilitas.
4. **Penyisihan penutupan langsung ke beban pokok menurut volume, sedangkan sel disusutkan garis lurus menurut waktu.** Dua dasar berbeda untuk aset dan kewajiban yang sama. Kewajiban penutupan juga tidak menambah nilai aset sel. Penyisihan dihitung dari estimasi yang labelnya "nilai kini", lalu saldonya diakresi. Perlu keputusan pemilik tentang perlakuan akuntansinya.
5. **Pekerjaan penutupan masuk dasar PPN masukan tetapi tidak menimbulkan utang atau akrual**, sama seperti docking dan pembelian truk. Tiga pengeluaran terbesar paket dianggap tunai penuh.
6. Saldo pembuka uang muka (1,3 miliar) tidak pernah diperhitungkan, jadi liabilitasnya menetap. Sifat umum `L2.E5.DIAKUI_MUKA` (mode kohort), sudah dikenal dari paket E5 lain.
7. Sanksi lingkungan (150 juta) mengurangi laba kena pajak karena koreksi fiskal hanya dari isian `L1.13.KOREKSI`.
8. Pungutan titipan dianggap diterima tunai pada bulan ditagih walaupun hari piutang kanal umum 45.

## 2. Celah registry baru

- **Satuan `L3.OPS62.JAM_ALAT_JALUR` tidak cocok dengan tujuannya.** Label "per jalur per hari", satuan jam/hari; mengisi `L2.E5.JAM_ALAT_UNIT` (jam per unit-waktu), yang dikalikan ton terolah. Bila pemakai mengisi 8 jam per hari, jam alat menjadi 8 × ton. Masukan ini mengisi 0,01 dan 0,006 sehingga masuk akal. K-23a menyebutnya.
- **`SKEN_VOL` terhitung dua kali di armada.** `TERJUAL` dan `TAGIH` sudah × (1 + SKEN_VOL); `L2.E6.VOL_BP` mengalikan `VOL_LAYANAN` lagi. Pola sama dengan yang dicatat di OPS-39. Tidak berdampak di masukan ini.
- **Pemakaian bahan olah E5 tanpa akun beban di TB.** `L2.E5.PAKAI_RP` berakun PERS_BAHAN; tidak ada baris lain yang membebankannya (E6 punya ARM_BBM dan ARM_BAHAN_AWAT). Jumlah akun laba rugi tanpa IDLE selisih dengan laba bersih sebesar bahan olah kumulatif (434.803.950; 777.521.700; 1.258.803.319). O.2 menyebut kontrolnya. Ini sifat engine E5, bukan khusus paket ini.
- **`L3.OPS62.LABA_KOTOR_TON` dan `PDPT_PER_TON` memakai pendapatan sebelum potongan dan klaim.** `F_JASA` dan `F_MATERIAL` menjumlah `PDPT_KOTOR`. Januari pembilang pendapatan 7.482.987.500 lawan pendapatan bersih laporan 7.281.994.400. Memo.
- Muatan per trip di `TRIP_ANGKUT` tidak dibatasi `KAP_MUATAN_TON`; kapasitas hanya dipakai `L2.E6.MUATAN_EFEKTIF`, yang tidak bertarif di sini.
- Celah 1 dan 2 CATATAN-PAKET: `HARI_PIUTANG` selesai di revisi 10 (R-b14); `F_ASET_SEL` dan `F_AMORT_KAPASITAS` tetap berlaku dan O.3 memberi peringatan.

## 3. Kebijakan lapis umum yang diubah (†)

K-01, K-03 sampai K-09, K-40, K-41, K-43, K-44, K-45, K-50, K-52, K-54 sampai K-58, K-61 sampai K-68, K-71, K-72, K-80 sampai K-86, K-90 sampai K-96, K-100 sampai K-104.
- K-68: kas dibatasi hidup (dana jaminan reklamasi), lewat arus kas investasi. K-71: revolver benar-benar ditarik di Maret.
- K-82, K-84, K-85, K-95, K-96, K-102: perlakuan bertanda menggantikan kalimat kerangka "lebih bayar disajikan sebagai aset". PPN lebih bayar teruji di Februari, PPh lebih bayar di Maret.
- K-81, K-96, K-100, K-102, K-103: ditambah provisi penutupan, sanksi, akresi, docking, dan truk kelolaan engine.
- Tanpa perubahan arti (K-02, K-42, K-51, K-53, K-60, K-70, K-87): disalin utuh dari OPS-39; sejak revisi 10 salinannya ada di `potongan_umum.md` dan dibaca `bangun_kebijakan.py` dari sana.

## 4. Mutasi (`MUTASI.csv`, 25 baris)

`lama` ada tepat sekali di rumus tiap `id`; rumus hasil terbaca parser. `bukti_mutasi.py` meniru tiap mutasi di hitung tangan: 25 dari 25 mengubah pos kunci. Uji dengan mesin adalah bagian mandor.
- Tidak mengubah pos laporan: `utilisasi armada memakai seluruh trip` (tertangkap lewat akun IDLE dan pos rinci).
- Tidak mengubah pos rinci, tertangkap pos laporan dan TB: `dasar piutang tidak dikurangi uang muka diperhitungkan`, `uang muka diterima tanpa PPN keluaran`, `PPN masukan lupa pekerjaan penutupan`, `sanksi tidak masuk pendapatan beban lain`, `PPN masukan lupa pembelian truk dan docking`.
- Tidak ada mutasi yang hanya tertangkap kunci rinci.
- Tarif pool kedua engine diuji (`tarif pool air ...`, `tarif bengkel ...`). Kedua engine tidak punya blok shift.

## 5. Cabang tak teruji oleh masukan ini

E5:
- Kapasitas jalur yang membatasi ton (pro rata dan ton ditolak karena penuh); jalur tidak tersedia.
- Upah borongan; bahan dan energi per layanan; batas nol jumlah dibeli.
- Blok konsesi selain provisi dan denda; insentif; sewa garis lurus; properti investasi; konten tayang.
- Siklus provisi lebih dari satu bulan (lapis khusus menetapkannya satu).
- Uang muka yang masanya habis di dalam horizon (masa 3 bulan, horizon 3 bulan); uang muka di lebih dari satu kanal.

E6:
- Seluruh rantai pendapatan armada; penanganan muatan; input berkelompok LAIN.
- Truk dengan utilisasi di atas 1; batas unit kelolaan dilepas; batas "paling banyak" penyusutan dan amortisasi; sisa umur kosong dengan saldo tidak nol.
- Porsi subkontrak selain truk umum × umum; klaim asuransi di lebih dari satu bulan.

Kedua engine: pool dengan jumlah basis nol; porsi bersama yang tidak berjumlah 1; porsi penjualan internal.

Lapis umum:
- Revolver yang dilunasi, berbunga, atau dibatasi plafon (baru ditarik di bulan terakhir).
- PPh tahun berjalan nol atau turun; rugi fiskal awal; pembayaran bonus; sisa masa saldo awal biaya dibayar di muka; aset habis umur di dalam horizon; sewa bertujuan JUAL atau UMUM.
- Porsi kena PPN selain 1; listing; ongkos kirim lapis umum; setoran modal; pencairan pinjaman; uang muka lapis umum; talangan; valas; derivatif; PPh final; skenario: kosong.

## 6. Yang belum selesai

Tidak ada untuk peran penulis. Kunci hitung tangan (penyusun kunci) dan uji mutasi dengan mesin (mandor) belum dibuat.

## 7. Revisi 10

Angka di bagian 1 sampai 6 menggambarkan keadaan sebelum revisi 10, kecuali yang diberi tanda.

**K-nn berubah.**
- R-a16: K-124; penegasan di K-111 dan K-125.
- R-a17: K-120, K-138, K-155, K-66, K-81, K-92.
- R-b14: O.1 dan O.3.
- Angka penanda saja: K-71, K-82, K-84, K-101, K-137.
- P(b) ditambah dua pembagi. Tidak ada akun TB baru.

**Perakit.** `bangun_kebijakan.py` dulu membaca KEBIJAKAN OPS-39. Tujuh paragraf umumnya disalin ke `potongan_umum.md`; sebelum penyuntingan, rakitan dari salinan itu sama byte demi byte dengan KEBIJAKAN lama.

**Pemeriksaan** (`hitung_tangan.py` diperbarui menurut kalimat baru, lawan `/tmp/s7/f/OPS-62` sesudah revisi; mesin tidak dijalankan):
- pos laporan 123 dari 123;
- POS-RINCI 309 dari 309 sel (40 pos);
- akun TB 438 dari 438;
- seluruhnya 1.583 sel baris dibanding, 0 beda (toleransi 1e-6 atau relatif 1e-9).

Batas bukti sama seperti sebelumnya: orang yang membaca rumus juga yang menulis kalimat dan skripnya.

**POS-RINCI.** `L3.OPS62.HARI_PIUTANG` ditambahkan, karena rumus itu memo dan tanpa pos rinci perbaikannya tidak bisa diuji.

**Mutasi.** 25 baris lama tetap terpasang dan tetap mengubah pos. Enam ditambah (jumlah 31): `IF_OVH_TUNAI`, `UNIT_BUKA_ASAL`, `PORSI_LEPAS`, `CAPEX_SUSUT`, `PENY_UNIT_BARU`, `HARI_PIUTANG`. Di hitung tangan 31 dari 31 mengubah pos kunci; uji dengan mesin bagian mandor. Mutasi hari piutang hanya tertangkap pos rinci.

**Cabang baru yang tak teruji.**
- `UNIT_BUKA_AWAL` (batas sisa saldo pembuka) tidak mengikat, jadi faktor (1 - porsi) di sana tidak berpengaruh.
- `BRUTO_LEPAS` nol dan batas bawah nol `PENY_UNIT_BARU` tidak mengikat: truk umum yang dilepas tidak punya pembelian model.
- Pelepasan lebih dari satu kali; bulan pertama tanpa unit kelolaan.

**Keraguan baru.**
1. **Pengurang penyusutan pembelian berumur lebih panjang dari kohort asalnya.** `CAPEX_SUSUT` negatif berjalan penuh `UMUR_UNIT` bulan sejak bulan lepas, sedangkan kohort yang dilepas habis lebih dulu. Batas nol menahan hasil negatif bila hanya ada satu kohort; bila ada pembelian lain yang masih disusutkan, ekornya mengurangi cicilan pembelian itu. Laten di sini.
2. **Truk dilepas Maret masih dihitung siap operasi di Maret** (`UNIT_TERSEDIA` = akhir bulan lalu), tetapi penyusutannya berhenti di Maret. Kapasitas dan beban memakai konvensi bulan yang berbeda.
3. **Dua isian pelepasan terpisah.** `UNIT_LEPAS` mengubah jumlah truk, `UNIT_LEPAS_KELOLA` mengubah nilai buku dan penyusutan. Bila hanya satu yang diisi, truk hilang dari armada tetapi tetap disusutkan, atau sebaliknya; tidak ada cek yang membandingkannya.
4. **Hari piutang memuat PPN di pembilang tetapi tidak di pembagi**, dan piutangnya sudah dikurangi uang muka sedangkan pembaginya kotor. Angkanya wajar tetapi tidak sebanding langsung dengan hari piutang per kanal di isian.
5. **Saldo pembuka akrual dan utang lain** tidak disesuaikan, jadi kas Januari bisa memuat penyesuaian sekali. Kebijakan menyebutnya.

## 8. Revisi 11

Angka dan jumlah di bagian 1 sampai 7 menggambarkan keadaan sebelum revisi 11. Celah "bahan E5 tanpa akun beban di TB" di bagian 2 selesai (R-b07).

**K-nn berubah.** K-71 (penanda), K-17 (laten), K-122. Bagian lain: O.2 (HPP, KAPITALISASI_BUNGA, kontrol TB, kalimat penutup) dan P(b). K-95 dan K-155 dibaca ulang; kalimatnya tetap benar.

**Perakit.** `bangun_kebijakan.py` hanya membaca `tertutup/` paket ini. Sebelum penyuntingan rakitannya sama byte demi byte dengan KEBIJAKAN lama, yang disimpan di `KEBIJAKAN-sebelum-revisi11.md`. Tidak ada yang perlu dibekukan.

**Pemeriksaan** (`hitung_tangan.py` diperbarui menurut kalimat baru, lawan `/tmp/s7/f/OPS-62`; mesin tidak dijalankan):
- pos laporan 123 dari 123; POS-RINCI 309 dari 309 sel; akun TB 444 dari 444 (148 akun);
- seluruhnya 1.583 sel baris dibanding, 0 beda.

`periksa_rev11.py` (keluaran sebelum lawan sesudah):
- sel laporan berubah 10 dari 5.973, semuanya turunan piutang klaim; akun TB lama berubah 2 dari 438 (`ARM_PIUTANG_KLAIM`, `KAS`);
- akun neraca berjumlah nol; akun laba rugi tanpa IDLE = minus laba bersih kumulatif di ketiga bulan; sisa IDLE 67.753.928 sejak Februari;
- akun HPP sama dengan jumlah biaya bahan E5 kumulatif.

Batas bukti sama seperti sebelumnya: orang yang membaca rumus juga yang menulis kalimat dan skripnya.

**POS-RINCI.** Tidak berubah; tidak ada id yang mati. Piutang klaim tidak menjadi pos rinci karena jumlahnya sudah 40 dan akun ARM_PIUTANG_KLAIM sudah menilainya.

**Mutasi.** 31 baris lama tetap ada tepat satu kali di rumusnya. Ditambah 2 (jumlah 33): `PIUTANG_KLAIM` tanpa batas, `BIAYA_BAHAN_T` dengan harga beli. Di hitung tangan 33 dari 33 mengubah pos kunci; uji dengan mesin bagian mandor. Mutasi harga beli merusak beban bahan tanpa merusak persediaan, jadi neraca hasil mutasinya tidak seimbang; itu disengaja. `UTANG_KONTRAKTOR` tidak diberi mutasi karena isiannya kosong dan hasilnya akan sama.

**Tidak teruji.** Utang kontraktor. Saldo pembuka piutang klaim yang tidak nol. Sisa klaim bulan lalu (bagian b) bernilai nol di sini karena Maret 31 hari lebih panjang daripada 30 hari klaim, jadi kalimat dan pembaginya tidak teruji; OPS-79 mengujinya. Tidak ada mutasi untuk bagian itu.

**Keraguan baru.**
1. **Klaim lebih tua dari bulan lalu hilang dari piutang.** Hanya `CEK_HARI_KLAIM` (memo) yang memberi tanda, dan di sini nilainya nol. Laten.
2. **Saldo pembuka piutang klaim dianggap cair seluruhnya di Januari**, berapa pun hari klaimnya. Laten, karena saldonya nol.
3. **Nama akun HPP menyesatkan.** Di paket ini isinya hanya bahan E5, sedangkan namanya "Beban pokok penjualan – per produk". O.2 menyebutnya.
